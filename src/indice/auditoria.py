"""Hash do cálculo reproduzível: mesmo input + parâmetros + versão,
mesmo hash e mesmo resultado. Segundo revisor reproduz antes de assinar."""
import hashlib
import json
from decimal import Decimal

from .parametros import VERSAO_CODIGO, VERSAO_METODOLOGIA, Parametros


def _canonico(obj) -> str:
    def conv(v):
        if isinstance(v, Decimal):
            return {"__decimal__": str(v)}
        raise TypeError(type(v).__name__)
    return json.dumps(obj, sort_keys=True, ensure_ascii=False,
                      separators=(",", ":"), default=conv)


def hash_do_calculo(ids_observacoes: list[str], params: Parametros,
                    contexto: dict | None = None) -> str:
    carga = {
        "observacoes": sorted(ids_observacoes),
        "parametros": params.como_dict(),
        "versao_metodologia": VERSAO_METODOLOGIA,
        "versao_codigo": VERSAO_CODIGO,
        "contexto": contexto or {},
    }
    return hashlib.sha256(_canonico(carga).encode("utf-8")).hexdigest()
