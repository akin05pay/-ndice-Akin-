"""Validação com rejeição motivada. Rejeitado é retido e contável, nunca apagado."""
from dataclasses import dataclass
from datetime import date

from .observacao import ELOS, EVIDENCIAS, Observacao


@dataclass(frozen=True)
class Decisao:
    observacao: Observacao
    estado: str  # valida | rejeitada
    motivos: tuple[str, ...] = ()


def validar(obs: Observacao, produtos: dict, pracas: dict,
            data_referencia: date | None = None,
            ids_documentos_vistos: set | None = None) -> Decisao:
    motivos: list[str] = []
    if obs.produto_slug not in produtos:
        motivos.append("produto_fora_do_cadastro")
    praca = pracas.get(obs.praca_codigo)
    if praca is None:
        motivos.append("praca_fora_do_cadastro")
    else:
        if obs.uf != praca["uf"]:
            motivos.append("uf_divergente_da_praca")
        if obs.regiao != praca["regiao"]:
            motivos.append("regiao_divergente_da_praca")
    if obs.elo not in ELOS:
        motivos.append("elo_invalido")
    if obs.tipo_evidencia not in EVIDENCIAS:
        motivos.append("tipo_evidencia_invalido")
    if obs.preco_unitario_declarado <= 0:
        motivos.append("preco_nao_positivo")
    if obs.quantidade <= 0:
        motivos.append("quantidade_nao_positiva")
    if not obs.grupo_independente:
        motivos.append("sem_grupo_independente")
    if not obs.informante_pseudonimizado:
        motivos.append("sem_informante_pseudonimizado")
    if obs.tipo_evidencia == "F" and not obs.fonte_codigo:
        motivos.append("fonte_publica_sem_fonte_codigo")
    if obs.tipo_evidencia == "F" and not obs.permissao_uso:
        motivos.append("fonte_sem_permissao_de_uso")
    try:
        evento = date.fromisoformat(obs.data_evento[:10])
    except ValueError:
        motivos.append("data_evento_invalida")
        evento = None
    if evento is not None and data_referencia is not None and evento > data_referencia:
        motivos.append("data_evento_futura")
    if ids_documentos_vistos is not None and obs.id in ids_documentos_vistos:
        motivos.append("duplicata")
    if not obs.verificar_hash():
        motivos.append("hash_invalido_ou_ausente")
    return Decisao(obs, "rejeitada" if motivos else "valida", tuple(motivos))


def validar_lote(observacoes, produtos, pracas, data_referencia=None):
    """Retorna (válidas, rejeitadas retidas com motivo)."""
    vistos: set = set()
    validas, rejeitadas = [], []
    for obs in observacoes:
        decisao = validar(obs, produtos, pracas, data_referencia, vistos)
        vistos.add(obs.id)
        (validas if decisao.estado == "valida" else rejeitadas).append(decisao)
    return validas, rejeitadas
