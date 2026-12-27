"""Célula produto x praça x elo: um voto por grupo, medianas por estrato,
hierarquia de suficiência A-E, suspensão honesta, dispersão e estimadores.

Dispersão (divergência contemporânea entre grupos) é separada de
volatilidade (variação ao longo do tempo). Nenhum dos dois é o outro.
"""
import math
import statistics
from dataclasses import dataclass, field
from decimal import Decimal

from .normalizacao import Normalizada
from .observacao import FORCA_EVIDENCIA
from .parametros import Parametros


def mediana(valores: list[Decimal]) -> Decimal:
    ordenados = sorted(valores)
    n = len(ordenados)
    meio = n // 2
    if n % 2:
        return ordenados[meio]
    return (ordenados[meio - 1] + ordenados[meio]) / 2


def _quantil(ordenados: list[Decimal], q: Decimal) -> Decimal:
    if len(ordenados) == 1:
        return ordenados[0]
    pos = q * (len(ordenados) - 1)
    baixo = int(pos)
    fracao = pos - baixo
    if baixo + 1 >= len(ordenados):
        return ordenados[-1]
    return ordenados[baixo] + fracao * (ordenados[baixo + 1] - ordenados[baixo])


@dataclass(frozen=True)
class VotoGrupo:
    grupo: str
    estrato: str
    preco: Decimal
    observacoes: int


@dataclass
class ResultadoCelula:
    produto_slug: str
    praca_codigo: str
    elo: str
    qualidade: str
    periodo: str
    estado: str  # publicando | suspensa
    nivel: str  # A B C D E
    uso_permitido: str
    preco: Decimal | None = None  # None na suspensão: nunca zero, nunca repetido
    unidade_canonica: str = "kg"
    grupos_por_estrato: dict = field(default_factory=dict)
    medianas_por_estrato: dict = field(default_factory=dict)
    pesos_efetivos: dict = field(default_factory=dict)
    dispersao_iqr: Decimal | None = None
    dispersao_mad: Decimal | None = None
    amostra_grupos: int = 0
    retidos_extremos: int = 0
    motivo_suspensao: str = ""
    rotulo: str = "observacao"  # observação rotulada; oficial exige governança
    estimadores_sombra: dict = field(default_factory=dict)


def votos_por_grupo(normalizadas: list[Normalizada]) -> list[VotoGrupo]:
    """Um voto por grupo independente, pela evidência mais forte presente."""
    por_grupo: dict[str, list[Normalizada]] = {}
    for item in normalizadas:
        por_grupo.setdefault(item.observacao.grupo_independente, []).append(item)
    votos = []
    for grupo in sorted(por_grupo):
        itens = por_grupo[grupo]
        mais_forte = max(itens, key=lambda i: FORCA_EVIDENCIA[i.observacao.tipo_evidencia])
        estrato = mais_forte.observacao.tipo_evidencia
        precos = [i.preco_canonico for i in itens
                  if i.observacao.tipo_evidencia == estrato]
        votos.append(VotoGrupo(grupo, estrato, mediana(precos), len(precos)))
    return votos


def _reter_extremos(votos: list[VotoGrupo], params: Parametros):
    """Extremo fica retido fora do cálculo até revisão documental."""
    por_estrato: dict[str, list[VotoGrupo]] = {}
    for voto in votos:
        por_estrato.setdefault(voto.estrato, []).append(voto)
    mantidos, retidos = [], 0
    for estrato in sorted(por_estrato):
        grupo_votos = por_estrato[estrato]
        precos = [v.preco for v in grupo_votos]
        med = mediana(precos)
        mad = mediana([abs(p - med) for p in precos])
        for voto in grupo_votos:
            extremo = False
            if len(grupo_votos) >= 5 and mad > 0:
                limite = params.multiplicador_mad * Decimal("1.4826") * mad
                extremo = abs(voto.preco - med) > limite
            elif med > 0:
                extremo = abs(voto.preco - med) / med > params.desvio_extremo_pct
            if extremo:
                retidos += 1
            else:
                mantidos.append(voto)
    return mantidos, retidos


def nivel_suficiencia(contagens: dict, params: Parametros) -> str:
    total = sum(contagens.values())
    for nivel in ("A", "B", "C", "D"):
        minimos = params.minimos[nivel]
        if total < minimos.get("total", 0):
            continue
        if all(contagens.get(e, 0) >= m for e, m in minimos.items() if e != "total"):
            return nivel
    return "E"


def _combinar(medianas: dict, params: Parametros):
    """Medianas por estrato com pesos fixos; renormalização só entre os
    estratos presentes, dentro da regra do nível, com pesos efetivos
    publicados. Inundar um estrato fraco move no máximo o peso dele."""
    presentes = {e: m for e, m in medianas.items() if e in params.pesos_estratos}
    soma_pesos = sum(params.pesos_estratos[e] for e in presentes)
    pesos_efetivos = {e: params.pesos_estratos[e] / soma_pesos for e in presentes}
    preco = sum(pesos_efetivos[e] * presentes[e] for e in presentes)
    return preco, pesos_efetivos


def estimadores_sombra(votos: list[VotoGrupo], params: Parametros) -> dict:
    """Desafiantes em sombra para competição futura fora da amostra.
    Sem dado real reservado, nenhum vencedor é declarado."""
    if not votos:
        return {}
    # Mediana ponderada: peso do estrato dividido entre seus grupos.
    contagens: dict[str, int] = {}
    for v in votos:
        contagens[v.estrato] = contagens.get(v.estrato, 0) + 1
    pares = sorted(
        (v.preco, params.pesos_estratos[v.estrato] / contagens[v.estrato])
        for v in votos)
    total_peso = sum(p for _, p in pares)
    acumulado, mediana_ponderada = Decimal(0), pares[-1][0]
    for preco, peso in pares:
        acumulado += peso
        if acumulado >= total_peso / 2:
            mediana_ponderada = preco
            break
    # Média aparada de 10% em cada cauda sobre os votos de grupo.
    precos = sorted(v.preco for v in votos)
    corte = int(len(precos) * 0.10)
    aparados = precos[corte:len(precos) - corte] if len(precos) - 2 * corte > 0 else precos
    media_aparada = sum(aparados) / len(aparados)
    return {
        "mediana_ponderada": mediana_ponderada,
        "media_aparada_10": media_aparada,
        "vencedor": None,
        "rotulo": "sombra_sem_dado_real_reservado",
    }


def calcular_celula(normalizadas: list[Normalizada], produto_slug: str,
                    praca_codigo: str, elo: str, qualidade: str, periodo: str,
                    params: Parametros | None = None) -> ResultadoCelula:
    params = params or Parametros()
    votos, retidos = _reter_extremos(votos_por_grupo(normalizadas), params)
    contagens: dict[str, int] = {}
    por_estrato: dict[str, list[Decimal]] = {}
    for voto in votos:
        contagens[voto.estrato] = contagens.get(voto.estrato, 0) + 1
        por_estrato.setdefault(voto.estrato, []).append(voto.preco)
    nivel = nivel_suficiencia(contagens, params)
    base = ResultadoCelula(
        produto_slug=produto_slug, praca_codigo=praca_codigo, elo=elo,
        qualidade=qualidade, periodo=periodo,
        estado="suspensa" if nivel == "E" else "publicando",
        nivel=nivel, uso_permitido=params.uso_permitido[nivel],
        unidade_canonica=(normalizadas[0].unidade_canonica if normalizadas else "kg"),
        grupos_por_estrato=contagens, amostra_grupos=len(votos),
        retidos_extremos=retidos,
    )
    if nivel == "E":
        base.motivo_suspensao = (
            f"evidencia_insuficiente: grupos_por_estrato={contagens} "
            f"abaixo_dos_minimos_do_nivel_D")
        return base
    medianas = {e: mediana(p) for e, p in sorted(por_estrato.items())}
    preco, pesos_efetivos = _combinar(medianas, params)
    todos = sorted(v.preco for v in votos)
    med_geral = mediana(todos)
    base.preco = preco
    base.medianas_por_estrato = medianas
    base.pesos_efetivos = pesos_efetivos
    base.dispersao_iqr = _quantil(todos, Decimal("0.75")) - _quantil(todos, Decimal("0.25"))
    base.dispersao_mad = mediana([abs(p - med_geral) for p in todos])
    base.estimadores_sombra = estimadores_sombra(votos, params)
    return base


def volatilidade_serie(precos: list[Decimal], minimo_retornos: int = 3):
    """Volatilidade = variação no tempo (desvio dos retornos log).
    Sem histórico mínimo, retorna None: 'sem histórico', não número emprestado."""
    if len(precos) - 1 < minimo_retornos or any(p <= 0 for p in precos):
        return None
    retornos = [math.log(float(b) / float(a)) for a, b in zip(precos, precos[1:])]
    return Decimal(str(statistics.pstdev(retornos)))


@dataclass
class ResultadoSpread:
    estado: str  # publicando | suspenso
    valor: Decimal | None = None
    valor_pct_sobre_base: Decimal | None = None
    motivo: str = ""
    periodo: str = ""


def spread(celula_a: ResultadoCelula, celula_b: ResultadoCelula) -> ResultadoSpread:
    """Spread A-B só com os dois lados válidos no mesmo período e
    especificação compatível; senão, suspensão própria (nunca zero)."""
    if celula_a.periodo != celula_b.periodo:
        return ResultadoSpread("suspenso", motivo="periodos_diferentes",
                               periodo=celula_a.periodo)
    if (celula_a.produto_slug, celula_a.qualidade) != (celula_b.produto_slug, celula_b.qualidade):
        return ResultadoSpread("suspenso", motivo="especificacao_incompativel",
                               periodo=celula_a.periodo)
    for lado, celula in (("a", celula_a), ("b", celula_b)):
        if celula.estado != "publicando" or celula.preco is None:
            return ResultadoSpread(
                "suspenso",
                motivo=f"lado_{lado}_suspenso_nivel_{celula.nivel}",
                periodo=celula_a.periodo)
    valor = celula_a.preco - celula_b.preco
    pct = valor / celula_b.preco if celula_b.preco else None
    return ResultadoSpread("publicando", valor, pct, periodo=celula_a.periodo)
