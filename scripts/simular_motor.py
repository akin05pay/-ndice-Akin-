#!/usr/bin/env python3
"""Cenários determinísticos do motor com dados SINTÉTICOS rotulados.

Nenhum número aqui é preço real ou oficial: é simulação para exercitar
célula forte, suspensão, inundação de declarados, spread e as três
referências de índice.

Uso: python3 scripts/simular_motor.py
"""
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from indice import (LivroObservacoes, Observacao, Parametros, calcular_celula,
                    carregar_pracas, carregar_produtos, celula_json,
                    hash_do_calculo, indice_json, indice_pontos, normalizar,
                    spread, spread_json, validar_lote)

PRODUTOS = carregar_produtos()
PRACAS = carregar_pracas()
PARAMS = Parametros()
PERIODO = "2026-12-simulacao"


def obs(id_, estrato, grupo, preco, produto="acai", praca="belem-pa",
        elo="E1", qualidade="fruto"):
    p = PRACAS[praca]
    return Observacao(
        id=id_, produto_slug=produto, praca_codigo=praca, uf=p["uf"],
        regiao=p["regiao"], elo=elo, qualidade=qualidade,
        unidade_declarada="kg", preco_unitario_declarado=Decimal(str(preco)),
        quantidade=Decimal("100"), tipo_evidencia=estrato,
        grupo_independente=grupo, informante_pseudonimizado=f"inf-{grupo}",
        data_evento="2026-12-20",
        fonte_codigo="boletim-sintetico" if estrato == "F" else "",
        permissao_uso="simulacao" if estrato == "F" else "")


def celula(observacoes, produto="acai", praca="belem-pa", elo="E1",
           qualidade="fruto"):
    livro = LivroObservacoes()
    seladas = [livro.adicionar(o) for o in observacoes]
    validas, rejeitadas = validar_lote(seladas, PRODUTOS, PRACAS, date(2026, 12, 27))
    normalizadas, nao_norm = [], []
    for decisao in validas:
        resultado = normalizar(decisao.observacao, PRODUTOS[produto])
        (normalizadas if hasattr(resultado, "preco_canonico") else nao_norm).append(resultado)
    resultado = calcular_celula(normalizadas, produto, praca, elo, qualidade,
                                PERIODO, PARAMS)
    hash_calculo = hash_do_calculo([o.id for o in seladas], PARAMS,
                                   {"celula": f"{produto}|{praca}|{elo}"})
    return resultado, hash_calculo, rejeitadas, nao_norm


def forte(prefixo, base):
    """Célula sintética forte: N=6, O=3, F=2, D=3 grupos."""
    itens = []
    for i in range(6):
        itens.append(obs(f"{prefixo}-n{i}", "N", f"{prefixo}-gn{i}", base + i * 0.1))
    for i in range(3):
        itens.append(obs(f"{prefixo}-o{i}", "O", f"{prefixo}-go{i}", base + 0.5 + i * 0.1))
    for i in range(2):
        itens.append(obs(f"{prefixo}-f{i}", "F", f"{prefixo}-gf{i}", base - 0.2 + i * 0.1))
    for i in range(3):
        itens.append(obs(f"{prefixo}-d{i}", "D", f"{prefixo}-gd{i}", base + 0.3 + i * 0.1))
    return itens


def main() -> int:
    print("=" * 72)
    print("MOTOR DO ÍNDICE AKIN v0 — SIMULAÇÃO (dados sintéticos, sem preço real)")
    print("Série de observação rotulada por evidência; nenhum preço oficial.")
    print("=" * 72)

    print("\na) célula forte (açaí, Belém, E1 produtor) — nível A/B publicando")
    resultado, h, _, _ = celula(forte("a", 18.0))
    print(f"  estado={resultado.estado} nível={resultado.nivel} "
          f"uso={resultado.uso_permitido}")
    print(f"  preço simulado=R$ {resultado.preco:.4f}/kg "
          f"grupos={resultado.grupos_por_estrato} "
          f"dispersão IQR={resultado.dispersao_iqr:.4f} MAD={resultado.dispersao_mad:.4f}")
    print(f"  pesos efetivos={ {k: str(v) for k, v in resultado.pesos_efetivos.items()} } "
          f"(hipótese 70/20/5/5)")
    print(f"  hash do cálculo={h[:16]}…")

    print("\nb) célula fraca (2 declarados) — suspende com motivo, sem preço")
    fraca, _, _, _ = celula([obs("b-d0", "D", "b-g0", 30), obs("b-d1", "D", "b-g1", 31)])
    print(f"  estado={fraca.estado} nível={fraca.nivel} preço={fraca.preco}")
    print(f"  motivo={fraca.motivo_suspensao}")

    print("\nc) inundação com 100 declarados a R$ 60 — estrato D só pesa 5%")
    inundada, _, _, _ = celula(forte("c", 18.0) + [
        obs(f"c-x{i}", "D", f"c-gx{i}", 60) for i in range(100)])
    print(f"  preço antes=R$ {resultado.preco:.4f} depois=R$ {inundada.preco:.4f} "
          f"nível={inundada.nivel} grupos={inundada.grupos_por_estrato}")
    print("  (a mediana D salta, mas entra só pelo peso do estrato)")

    print("\nd) spread varejo-produtor e sua suspensão sem um lado")
    varejo_obs = [obs(o.id.replace("a-", "v-"), o.tipo_evidencia,
                      o.grupo_independente.replace("a-", "v-"),
                      o.preco_unitario_declarado + Decimal("7"), elo="E5")
                  for o in forte("a", 18.0)]
    varejo, _, _, _ = celula(varejo_obs, elo="E5")
    sp = spread(varejo, resultado)
    print(f"  spread E5-E1 simulado=R$ {sp.valor:.4f}/kg "
          f"({sp.valor_pct_sobre_base * 100:.1f}% sobre E1) estado={sp.estado}")
    sp_suspenso = spread(varejo, fraca)
    print(f"  spread com lado suspenso: estado={sp_suspenso.estado} "
          f"valor={sp_suspenso.valor} motivo={sp_suspenso.motivo}")

    print("\ne) índice integral suspende e parcial publica com cobertura")
    pares = []
    for i in range(10):
        pares.append({"chave": f"celula-{i}", "peso": Decimal("0.10"),
                      "preco_atual": Decimal("10.20") if i < 9 else None,
                      "preco_anterior": Decimal("10.00")})
    integral = indice_pontos(pares, "integral", params=PARAMS)
    parcial = indice_pontos(pares, "parcial", params=PARAMS)
    print(f"  integral: estado={integral.estado} cobertura={integral.cobertura_peso} "
          f"ausentes={integral.ausentes} motivo={integral.motivo}")
    print(f"  parcial:  estado={parcial.estado} nível={parcial.nivel_pontos:.2f} pontos "
          f"(base 1000) cobertura={parcial.cobertura_peso} ausentes={parcial.ausentes}")

    print("\nJSON de publicação da célula forte (metadados obrigatórios):")
    import json
    print(json.dumps(celula_json(resultado, "janela_simulacao", h),
                     ensure_ascii=False, indent=1)[:900], "…")
    print("\nSIMULAÇÃO encerrada. Dado real vem da captação; oficial exige governança.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
