"""Testes do motor de cálculo v0. Dados sintéticos, sem preço real."""
import sys
import unittest
from dataclasses import replace
from datetime import date
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from indice import (LivroObservacoes, Observacao, Parametros, agregar,
                    aplicar_tetos, calcular_celula, carregar_pracas,
                    carregar_produtos, celula_json, hash_do_calculo,
                    indice_pontos, normalizar, referencia_contratual, spread,
                    validar_lote, volatilidade_serie, votos_por_grupo)
from indice.celula import ResultadoCelula

PRODUTOS = carregar_produtos()
PRACAS = carregar_pracas()
PARAMS = Parametros()
D = Decimal


def obs(id_, estrato="N", grupo="g1", preco="18", produto="acai",
        praca="belem-pa", elo="E1", unidade="kg", **kw):
    p = PRACAS[praca]
    return Observacao(
        id=id_, produto_slug=produto, praca_codigo=praca, uf=p["uf"],
        regiao=p["regiao"], elo=elo, qualidade="fruto",
        unidade_declarada=unidade, preco_unitario_declarado=D(preco),
        quantidade=D("100"), tipo_evidencia=estrato,
        grupo_independente=grupo, informante_pseudonimizado=f"inf-{grupo}",
        data_evento="2026-12-20",
        fonte_codigo="boletim" if estrato == "F" else "",
        permissao_uso="teste" if estrato == "F" else "", **kw)


def pipeline(observacoes, produto="acai", praca="belem-pa", elo="E1"):
    livro = LivroObservacoes()
    seladas = [livro.adicionar(o) for o in observacoes]
    validas, rejeitadas = validar_lote(seladas, PRODUTOS, PRACAS, date(2026, 12, 27))
    normalizadas, nao_norm = [], []
    for decisao in validas:
        r = normalizar(decisao.observacao, PRODUTOS[produto])
        (normalizadas if hasattr(r, "preco_canonico") else nao_norm).append(r)
    celula = calcular_celula(normalizadas, produto, praca, elo, "fruto",
                             "2026-12", PARAMS)
    return celula, seladas, rejeitadas, nao_norm, normalizadas


def forte(prefixo="a", base=18):
    itens = [obs(f"{prefixo}-n{i}", "N", f"{prefixo}-gn{i}", str(base + i * 0.1))
             for i in range(6)]
    itens += [obs(f"{prefixo}-o{i}", "O", f"{prefixo}-go{i}", str(base + 0.5 + i * 0.1))
              for i in range(3)]
    itens += [obs(f"{prefixo}-f{i}", "F", f"{prefixo}-gf{i}", str(base - 0.2 + i * 0.1))
              for i in range(2)]
    itens += [obs(f"{prefixo}-d{i}", "D", f"{prefixo}-gd{i}", str(base + 0.3 + i * 0.1))
              for i in range(3)]
    return itens


class TestObservacaoEValidacao(unittest.TestCase):
    def test_hash_encadeado_e_imutabilidade(self):
        livro = LivroObservacoes()
        a = livro.adicionar(obs("1"))
        b = livro.adicionar(obs("2", grupo="g2"))
        self.assertTrue(livro.verificar_cadeia())
        self.assertEqual(b.hash_anterior, a.hash)
        with self.assertRaises(Exception):
            a.preco_unitario_declarado = D("99")  # frozen

    def test_correcao_e_versao_nova(self):
        livro = LivroObservacoes()
        original = livro.adicionar(obs("1"))
        corrigida = livro.corrigir(original, obs("1b", preco="19"))
        self.assertEqual(corrigida.versao_de, "1")
        self.assertEqual(len(livro.itens), 2)
        self.assertTrue(livro.verificar_cadeia())

    def test_rejeicao_motivada_e_retida(self):
        _, _, rejeitadas, _, _ = pipeline([
            obs("x1", produto="produto-inexistente"),
            obs("x2", preco="-5"),
            obs("x3", grupo=""),
        ])
        self.assertEqual(len(rejeitadas), 3)
        motivos = {m for r in rejeitadas for m in r.motivos}
        self.assertIn("produto_fora_do_cadastro", motivos)
        self.assertIn("preco_nao_positivo", motivos)
        self.assertIn("sem_grupo_independente", motivos)

    def test_intencao_futura_nao_entra_no_preco(self):
        com_intencao = [replace(o, intencao_tipo="intencao_venda",
                                intencao_preco=D("999")) for o in forte()]
        celula, *_ = pipeline(com_intencao)
        referencia, *_ = pipeline(forte())
        self.assertEqual(celula.preco, referencia.preco)


class TestNormalizacao(unittest.TestCase):
    def _norm(self, o):
        livro = LivroObservacoes()
        return normalizar(livro.adicionar(o), PRODUTOS[o.produto_slug])

    def test_tonelada_para_kg(self):
        r = self._norm(obs("1", preco="18000", unidade="tonelada"))
        self.assertEqual(r.preco_canonico, D("18"))

    def test_caixa_sem_fator_documentado_recusada(self):
        r = self._norm(obs("1", preco="360", unidade="caixa"))
        self.assertEqual(r.motivo, "embalagem_sem_fator_documentado")

    def test_caixa_com_fator_e_prova_converte(self):
        r = self._norm(obs("1", preco="360", unidade="caixa",
                           fator_documentado=D("20"),
                           prova_conversao="peso_liquido_nota_123"))
        self.assertEqual(r.preco_canonico, D("18"))

    def test_grafia_desconhecida_nao_converte(self):
        r = self._norm(obs("1", preco="10", unidade="VERDE"))
        self.assertEqual(r.motivo, "unidade_sem_conversao_documentada")


class TestCelula(unittest.TestCase):
    def test_um_voto_por_grupo_pela_evidencia_mais_forte(self):
        itens = [obs("1", "D", "g1", "30"), obs("2", "N", "g1", "18"),
                 obs("3", "N", "g1", "20")]
        _, _, _, _, normalizadas = pipeline(itens)
        votos = votos_por_grupo(normalizadas)
        self.assertEqual(len(votos), 1)
        self.assertEqual(votos[0].estrato, "N")
        self.assertEqual(votos[0].preco, D("19"))

    def test_celula_forte_nivel_a(self):
        celula, *_ = pipeline(forte())
        self.assertEqual((celula.estado, celula.nivel), ("publicando", "A"))
        self.assertEqual(celula.pesos_efetivos["N"], D("0.70"))

    def test_abundancia_de_n_dispensa_evidencia_fraca(self):
        celula, *_ = pipeline([obs(f"n{i}", "N", f"g{i}", "18") for i in range(8)])
        self.assertEqual(celula.nivel, "A")
        self.assertEqual(celula.pesos_efetivos, {"N": D(1)})

    def test_celula_fraca_suspende_sem_preco(self):
        celula, *_ = pipeline([obs("1", "D", "g1", "30"), obs("2", "D", "g2", "31")])
        self.assertEqual((celula.estado, celula.nivel), ("suspensa", "E"))
        self.assertIsNone(celula.preco)
        self.assertTrue(celula.motivo_suspensao)

    def test_nivel_d_publica_como_inteligencia(self):
        celula, *_ = pipeline([obs(f"d{i}", "D", f"g{i}", "18") for i in range(3)])
        self.assertEqual(celula.nivel, "D")
        self.assertEqual(celula.uso_permitido, "inteligencia_de_mercado")

    def test_inundacao_de_declarados_limitada_ao_peso_do_estrato(self):
        base, *_ = pipeline(forte())
        inundada, *_ = pipeline(forte() + [
            obs(f"x{i}", "D", f"gx{i}", "60") for i in range(100)])
        movimento = inundada.preco - base.preco
        # Mediana D salta de ~18,4 para 60; movimento máximo = 5% do salto.
        self.assertLessEqual(movimento, D("0.05") * (D("60") - D("18")) + D("0.01"))
        self.assertGreater(movimento, 0)

    def test_extremo_retido_fora_do_calculo(self):
        itens = [obs(f"n{i}", "N", f"g{i}", "18") for i in range(7)]
        itens.append(obs("nX", "N", "gX", "90"))
        celula, *_ = pipeline(itens)
        self.assertGreaterEqual(celula.retidos_extremos, 1)
        self.assertEqual(celula.preco, D("18"))

    def test_dispersao_nao_e_volatilidade(self):
        celula, *_ = pipeline(forte())
        self.assertIsNotNone(celula.dispersao_iqr)
        self.assertIsNone(volatilidade_serie([D("18"), D("19")]))  # sem histórico
        vol = volatilidade_serie([D("18"), D("19"), D("18"), D("20"), D("19")])
        self.assertIsNotNone(vol)
        self.assertGreater(vol, 0)

    def test_estimadores_sombra_sem_vencedor(self):
        celula, *_ = pipeline(forte())
        self.assertIn("mediana_ponderada", celula.estimadores_sombra)
        self.assertIn("media_aparada_10", celula.estimadores_sombra)
        self.assertIsNone(celula.estimadores_sombra["vencedor"])


class TestSpreadEAgregacao(unittest.TestCase):
    def _celula_resultado(self, preco, estado="publicando", nivel="A", elo="E1"):
        return ResultadoCelula("acai", "belem-pa", elo, "fruto", "2026-12",
                               estado, nivel, "uso", preco=preco)

    def test_spread_dois_lados_validos(self):
        sp = spread(self._celula_resultado(D("25"), elo="E5"),
                    self._celula_resultado(D("18")))
        self.assertEqual(sp.estado, "publicando")
        self.assertEqual(sp.valor, D("7"))

    def test_spread_suspenso_sem_um_lado(self):
        sp = spread(self._celula_resultado(D("25"), elo="E5"),
                    self._celula_resultado(None, "suspensa", "E"))
        self.assertEqual(sp.estado, "suspenso")
        self.assertIsNone(sp.valor)

    def test_agregado_com_cobertura(self):
        celulas = [self._celula_resultado(D("18")),
                   self._celula_resultado(None, "suspensa", "E")]
        agregado = agregar(celulas, "Norte")
        self.assertEqual(agregado.cobertura_celulas, D("0.5"))
        self.assertEqual(agregado.nivel_preco, D("18"))


class TestCestaEIndice(unittest.TestCase):
    def test_tetos_15_25_respeitados(self):
        alimentos = [f"alimento-{i}" for i in range(10)]
        regioes = ["Norte", "Nordeste", "Sudeste", "Sul", "Centro-Oeste"]
        alvo = {f"c{i}": D("0.40") if i == 0 else D("0.0667") for i in range(10)}
        alimento = {f"c{i}": alimentos[i] for i in range(10)}
        regiao = {f"c{i}": regioes[i % 5] for i in range(10)}
        pesos, motivo = aplicar_tetos(alvo, alimento, regiao, PARAMS)
        self.assertIsNotNone(pesos, motivo)
        self.assertLessEqual(max(pesos.values()), D("0.15") + D("0.000001"))
        por_regiao = {}
        for chave, peso in pesos.items():
            por_regiao[regiao[chave]] = por_regiao.get(regiao[chave], D(0)) + peso
        self.assertLessEqual(max(por_regiao.values()), D("0.25") + D("0.000001"))
        self.assertAlmostEqual(float(sum(pesos.values())), 1.0, places=6)

    def test_tetos_inviaveis_declarados(self):
        pesos, motivo = aplicar_tetos(
            {"c1": D(1)}, {"c1": "arroz"}, {"c1": "Sul"}, PARAMS)
        self.assertIsNone(pesos)
        self.assertIn("inviavel", motivo)

    def _pares(self, validos=9, total=10):
        return [{"chave": f"c{i}", "peso": D("0.10"),
                 "preco_atual": D("10.20") if i < validos else None,
                 "preco_anterior": D("10.00")} for i in range(total)]

    def test_integral_suspende_parcial_publica(self):
        integral = indice_pontos(self._pares(), "integral", params=PARAMS)
        parcial = indice_pontos(self._pares(), "parcial", params=PARAMS)
        self.assertEqual(integral.estado, "suspenso")
        self.assertEqual(parcial.estado, "publicando")
        self.assertEqual(parcial.nivel_pontos, D("1020.00"))
        self.assertEqual(parcial.ausentes, ["c9"])

    def test_parcial_abaixo_da_cobertura_suspende(self):
        parcial = indice_pontos(self._pares(validos=5), "parcial", params=PARAMS)
        self.assertEqual(parcial.estado, "suspenso")

    def test_referencia_contratual_usa_substituta(self):
        suspensa = ResultadoCelula("acai", "belem-pa", "E1", "fruto", "2026-12",
                                   "suspensa", "E", "suspensao")
        substituta = ResultadoCelula("acai", "macapa-ap", "E1", "fruto", "2026-12",
                                     "publicando", "B", "referencia_comercial",
                                     preco=D("17"))
        resultado = referencia_contratual(
            {"belem": suspensa, "macapa": substituta},
            {"celula_principal": "belem", "nivel_minimo": "B",
             "substitutas": [{"celula": "macapa", "diferencial": "1.50"}]})
        self.assertEqual(resultado.estado, "publicando")
        self.assertEqual(resultado.preco, D("18.50"))
        self.assertTrue(resultado.contingencia_aplicada)


class TestAuditoriaEPublicacao(unittest.TestCase):
    def test_hash_reproduzivel_e_determinismo(self):
        celula1, seladas, *_ = pipeline(forte())
        celula2, *_ = pipeline(forte())
        self.assertEqual(celula1.preco, celula2.preco)
        h1 = hash_do_calculo([o.id for o in seladas], PARAMS, {"c": "acai"})
        h2 = hash_do_calculo([o.id for o in reversed(seladas)], PARAMS, {"c": "acai"})
        self.assertEqual(h1, h2)

    def test_publicacao_com_metadados_obrigatorios(self):
        celula, seladas, *_ = pipeline(forte())
        doc = celula_json(celula, "janela_teste",
                          hash_do_calculo([o.id for o in seladas], PARAMS))
        for campo in ("nivel_evidencia", "amostra_grupos", "janela",
                      "hash_calculo", "rotulo", "versao_metodologia"):
            self.assertIn(campo, doc)
        self.assertEqual(doc["rotulo"], "observacao")

    def test_suspensao_publica_preco_nulo_nao_zero(self):
        celula, *_ = pipeline([obs("1", "D", "g1", "30")])
        doc = celula_json(celula, "janela_teste", "hash")
        self.assertIsNone(doc["preco"])
        self.assertEqual(doc["estado"], "suspensa")


if __name__ == "__main__":
    unittest.main()
