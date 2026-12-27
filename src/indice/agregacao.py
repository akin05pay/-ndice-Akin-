"""Agregações com cobertura declarada, cesta com tetos 15%/25% e as três
referências: integral, parcial e contratual. Nomes distintos, regras distintas.
"""
from dataclasses import dataclass, field
from decimal import Decimal

from .celula import ResultadoCelula, mediana
from .parametros import Parametros


@dataclass
class Agregado:
    recorte: str
    estado: str
    nivel_preco: Decimal | None = None
    cobertura_celulas: Decimal = Decimal(0)
    celulas_validas: int = 0
    celulas_cadastradas: int = 0
    motivo: str = ""


def agregar(celulas: list[ResultadoCelula], recorte: str) -> Agregado:
    """Nível agregado = mediana dos preços de célula válidos (nunca média
    simples de preços brutos), sempre com cobertura publicada."""
    validas = [c for c in celulas if c.estado == "publicando" and c.preco is not None]
    total = len(celulas)
    cobertura = Decimal(len(validas)) / total if total else Decimal(0)
    if not validas:
        return Agregado(recorte, "suspenso", cobertura_celulas=cobertura,
                        celulas_validas=0, celulas_cadastradas=total,
                        motivo="sem_celula_valida_no_recorte")
    return Agregado(recorte, "publicando",
                    nivel_preco=mediana([c.preco for c in validas]),
                    cobertura_celulas=cobertura, celulas_validas=len(validas),
                    celulas_cadastradas=total)


def aplicar_tetos(pesos_alvo: dict[str, Decimal], alimento: dict[str, str],
                  regiao: dict[str, str], params: Parametros | None = None):
    """Redistribuição iterativa proporcional com tetos simultâneos:
    nenhum alimento > 15%, nenhuma região > 25%, soma 100%.
    Inviável retorna (None, motivo): o motor nunca relaxa teto em silêncio."""
    params = params or Parametros()
    alimentos = set(alimento.values())
    regioes = set(regiao.values())
    if len(alimentos) < 7:
        return None, f"inviavel: {len(alimentos)} alimentos < 7 para teto de 15%"
    if len(regioes) < 4:
        return None, f"inviavel: {len(regioes)} regioes < 4 para teto de 25%"
    total = sum(pesos_alvo.values())
    if total <= 0:
        return None, "inviavel: pesos-alvo somam zero"
    pesos = {k: v / total for k, v in pesos_alvo.items()}
    for _ in range(1000):
        mudou = False
        for dimensao, teto in ((alimento, params.teto_alimento),
                               (regiao, params.teto_regiao)):
            grupos: dict[str, list[str]] = {}
            for chave in pesos:
                grupos.setdefault(dimensao[chave], []).append(chave)
            for membros in grupos.values():
                soma = sum(pesos[m] for m in membros)
                if soma > teto:
                    excesso = soma - teto
                    for m in membros:
                        pesos[m] -= excesso * (pesos[m] / soma)
                    fora = [k for k in pesos if k not in membros]
                    soma_fora = sum(pesos[k] for k in fora)
                    if soma_fora <= 0:
                        return None, "inviavel: sem massa fora do grupo no teto"
                    for k in fora:
                        pesos[k] += excesso * (pesos[k] / soma_fora)
                    mudou = True
        if not mudou:
            break
    # Verificação final dos tetos (tolerância numérica declarada).
    tol = Decimal("0.000001")
    for dimensao, teto in ((alimento, params.teto_alimento),
                           (regiao, params.teto_regiao)):
        somas: dict[str, Decimal] = {}
        for chave, peso in pesos.items():
            somas[dimensao[chave]] = somas.get(dimensao[chave], Decimal(0)) + peso
        if any(s > teto + tol for s in somas.values()):
            return None, "inviavel: tetos nao convergiram"
    soma_total = sum(pesos.values())
    pesos = {k: v / soma_total for k, v in pesos.items()}
    return pesos, ""


@dataclass
class ResultadoIndice:
    referencia: str  # integral | parcial
    estado: str  # publicando | suspenso
    nivel_pontos: Decimal | None = None
    variacao: Decimal | None = None
    cobertura_peso: Decimal = Decimal(0)
    ausentes: list = field(default_factory=list)
    motivo: str = ""
    rotulo: str = "observacao"


def indice_pontos(pares: list[dict], referencia: str = "integral",
                  nivel_anterior: Decimal | None = None,
                  params: Parametros | None = None) -> ResultadoIndice:
    """pares: [{chave, peso, preco_atual, preco_anterior}] com preço None
    quando a célula suspendeu. Integral exige 100% do peso; parcial exige
    cobertura mínima declarada e divulga a composição ausente."""
    params = params or Parametros()
    nivel_anterior = nivel_anterior or params.base_pontos
    peso_total = sum(p["peso"] for p in pares)
    validos = [p for p in pares
               if p["preco_atual"] is not None and p["preco_anterior"]]
    ausentes = [p["chave"] for p in pares if p not in validos]
    peso_valido = sum(p["peso"] for p in validos)
    cobertura = peso_valido / peso_total if peso_total else Decimal(0)
    if referencia == "integral" and cobertura < 1:
        return ResultadoIndice(referencia, "suspenso", cobertura_peso=cobertura,
                               ausentes=ausentes,
                               motivo="integral_exige_pares_para_100pct_do_peso")
    if referencia == "parcial" and cobertura < params.cobertura_minima_parcial:
        return ResultadoIndice(
            referencia, "suspenso", cobertura_peso=cobertura, ausentes=ausentes,
            motivo=f"cobertura_abaixo_do_minimo_{params.cobertura_minima_parcial}")
    if referencia not in ("integral", "parcial"):
        return ResultadoIndice(referencia, "suspenso", motivo="referencia_desconhecida")
    variacao = sum(
        (p["peso"] / peso_valido) * (p["preco_atual"] / p["preco_anterior"] - 1)
        for p in validos)
    return ResultadoIndice(referencia, "publicando",
                           nivel_pontos=nivel_anterior * (1 + variacao),
                           variacao=variacao, cobertura_peso=cobertura,
                           ausentes=ausentes)


@dataclass
class ResultadoContratual:
    estado: str
    preco: Decimal | None = None
    fonte: str = ""
    contingencia_aplicada: str = ""
    motivo: str = ""


def referencia_contratual(celulas: dict[str, ResultadoCelula],
                          especificacao: dict) -> ResultadoContratual:
    """Liquidação contratual segue a cascata escrita no nascimento do
    contrato: célula principal -> substitutas com diferencial publicado.
    Contrato nenhum descobre no vencimento como liquida."""
    nivel_minimo = especificacao.get("nivel_minimo", "B")
    ordem_nivel = {"A": 4, "B": 3, "C": 2, "D": 1, "E": 0}
    principal = celulas.get(especificacao["celula_principal"])
    if (principal is not None and principal.estado == "publicando"
            and ordem_nivel[principal.nivel] >= ordem_nivel[nivel_minimo]):
        return ResultadoContratual("publicando", principal.preco,
                                   fonte=especificacao["celula_principal"])
    for substituta in especificacao.get("substitutas", []):
        celula = celulas.get(substituta["celula"])
        if (celula is not None and celula.estado == "publicando"
                and ordem_nivel[celula.nivel] >= ordem_nivel[nivel_minimo]):
            return ResultadoContratual(
                "publicando",
                celula.preco + Decimal(str(substituta.get("diferencial", 0))),
                fonte=substituta["celula"],
                contingencia_aplicada=substituta.get(
                    "descricao", "praca_substituta_com_diferencial_publicado"))
    return ResultadoContratual(
        "suspenso",
        motivo="nenhuma_celula_da_cascata_atingiu_o_nivel_minimo",
        contingencia_aplicada=especificacao.get(
            "contingencia_final", "comite_com_ata_publica"))
