"""Motor de cálculo do Índice AKIN (v0, simulação/observação rotulada).

Nenhum preço oficial é declarado por este código: série de observação
rotulada por nível de evidência A-E, suspensão honesta sem amostra.
"""
from .agregacao import (agregar, aplicar_tetos, indice_pontos,
                        referencia_contratual)
from .auditoria import hash_do_calculo
from .cadastros import carregar_pracas, carregar_produtos
from .celula import (calcular_celula, estimadores_sombra, spread,
                     volatilidade_serie, votos_por_grupo)
from .normalizacao import normalizar
from .observacao import LivroObservacoes, Observacao
from .parametros import Parametros
from .publicacao import celula_json, indice_json, spread_json
from .validacao import validar, validar_lote

__all__ = [
    "LivroObservacoes", "Observacao", "Parametros", "agregar",
    "aplicar_tetos", "calcular_celula", "carregar_pracas",
    "carregar_produtos", "celula_json", "estimadores_sombra",
    "hash_do_calculo", "indice_json", "indice_pontos", "normalizar",
    "referencia_contratual", "spread", "spread_json", "validar",
    "validar_lote", "volatilidade_serie", "votos_por_grupo",
]
