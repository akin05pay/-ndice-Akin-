"""Publicação em JSON com metadados obrigatórios. Sem nível, amostra,
janela e hash, o número não sai do motor. Suspensão publica como suspensão."""
from decimal import Decimal

from .agregacao import ResultadoIndice
from .celula import ResultadoCelula, ResultadoSpread
from .parametros import VERSAO_CODIGO, VERSAO_METODOLOGIA


def _num(valor: Decimal | None):
    return None if valor is None else float(valor.quantize(Decimal("0.000001")))


def celula_json(celula: ResultadoCelula, janela: str, hash_calculo: str) -> dict:
    return {
        "tipo": "celula",
        "produto": celula.produto_slug,
        "praca": celula.praca_codigo,
        "elo": celula.elo,
        "qualidade": celula.qualidade,
        "periodo": celula.periodo,
        "janela": janela,
        "estado": celula.estado,
        "nivel_evidencia": celula.nivel,
        "uso_permitido": celula.uso_permitido,
        "preco": _num(celula.preco),
        "unidade_canonica": celula.unidade_canonica,
        "amostra_grupos": celula.amostra_grupos,
        "grupos_por_estrato": celula.grupos_por_estrato,
        "medianas_por_estrato": {k: _num(v) for k, v in celula.medianas_por_estrato.items()},
        "pesos_efetivos": {k: _num(v) for k, v in celula.pesos_efetivos.items()},
        "dispersao_iqr": _num(celula.dispersao_iqr),
        "dispersao_mad": _num(celula.dispersao_mad),
        "retidos_extremos": celula.retidos_extremos,
        "motivo_suspensao": celula.motivo_suspensao or None,
        "rotulo": celula.rotulo,
        "hash_calculo": hash_calculo,
        "versao_metodologia": VERSAO_METODOLOGIA,
        "versao_codigo": VERSAO_CODIGO,
    }


def spread_json(resultado: ResultadoSpread, descricao: str) -> dict:
    return {
        "tipo": "spread",
        "descricao": descricao,
        "periodo": resultado.periodo,
        "estado": resultado.estado,
        "valor": _num(resultado.valor),
        "valor_pct_sobre_base": _num(resultado.valor_pct_sobre_base),
        "motivo": resultado.motivo or None,
        "rotulo": "observacao",
        "versao_metodologia": VERSAO_METODOLOGIA,
    }


def indice_json(resultado: ResultadoIndice, periodo: str, hash_calculo: str) -> dict:
    return {
        "tipo": "indice",
        "referencia": resultado.referencia,
        "periodo": periodo,
        "estado": resultado.estado,
        "nivel_pontos": _num(resultado.nivel_pontos),
        "variacao": _num(resultado.variacao),
        "cobertura_peso": _num(resultado.cobertura_peso),
        "composicao_ausente": resultado.ausentes,
        "motivo": resultado.motivo or None,
        "rotulo": resultado.rotulo,
        "hash_calculo": hash_calculo,
        "versao_metodologia": VERSAO_METODOLOGIA,
        "versao_codigo": VERSAO_CODIGO,
    }
