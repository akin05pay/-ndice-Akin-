"""Normalização para a unidade canônica só com fator documentado.

Fator da unidade (tonelada->kg) é do registro; fator da embalagem
(caixa->kg) exige peso/fator documentado na observação, com prova.
Faixa de peso e grafia desconhecida não convertem: ficam retidas.
"""
from dataclasses import dataclass
from decimal import Decimal

from .observacao import Observacao

# quantidade na unidade-base da dimensão por unidade declarada
_MASSA_KG = {"g": Decimal("0.001"), "kg": Decimal(1),
             "arroba (15 kg)": Decimal(15), "tonelada": Decimal(1000)}
_VOLUME_LITRO = {"ml": Decimal("0.001"), "litro": Decimal(1)}
_CONTAGEM = {"unidade": Decimal(1), "dúzia": Decimal(12), "cento": Decimal(100),
             "cabeça": Decimal(1)}
_DIMENSOES = [_MASSA_KG, _VOLUME_LITRO, _CONTAGEM]
EMBALAGENS = {"caixa", "saco", "saca", "bandeja", "fardo", "engradado", "lata"}


@dataclass(frozen=True)
class Normalizada:
    observacao: Observacao
    preco_canonico: Decimal
    unidade_canonica: str
    fator_aplicado: Decimal  # qtd. canônica por unidade declarada
    prova: str


@dataclass(frozen=True)
class NaoNormalizavel:
    observacao: Observacao
    motivo: str


def _fator_registro(declarada: str, canonica: str) -> Decimal | None:
    if declarada == canonica:
        return Decimal(1)
    for dimensao in _DIMENSOES:
        if declarada in dimensao and canonica in dimensao:
            if declarada == "cabeça" or canonica == "cabeça":
                return None  # cabeça não converte para unidade genérica
            return dimensao[declarada] / dimensao[canonica]
    return None


def normalizar(obs: Observacao, produto: dict) -> Normalizada | NaoNormalizavel:
    canonica = produto["unidade_canonica"]
    declarada = obs.unidade_declarada.strip().lower()
    if declarada in EMBALAGENS:
        if obs.fator_documentado is None or obs.fator_documentado <= 0:
            return NaoNormalizavel(obs, "embalagem_sem_fator_documentado")
        if not obs.prova_conversao:
            return NaoNormalizavel(obs, "embalagem_sem_prova_de_conversao")
        fator = obs.fator_documentado
        prova = obs.prova_conversao
    else:
        fator = _fator_registro(declarada, canonica)
        if fator is None:
            if obs.fator_documentado is not None and obs.prova_conversao:
                fator = obs.fator_documentado
                prova = obs.prova_conversao
            else:
                return NaoNormalizavel(obs, "unidade_sem_conversao_documentada")
        else:
            prova = f"registro_de_unidades:{declarada}->{canonica}"
    preco = obs.preco_unitario_declarado / fator
    return Normalizada(obs, preco, canonica, fator, prova)
