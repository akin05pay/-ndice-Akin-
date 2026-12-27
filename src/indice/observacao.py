"""Observação imutável com hash encadeado.

Correção nunca edita: gera observação nova com ``versao_de`` apontando para
a anterior. Intenção futura é bloco separado e nunca entra no preço.
"""
import hashlib
import json
from dataclasses import dataclass, field, replace
from decimal import Decimal

ELOS = {"E1": "produtor", "E2": "agregacao", "E3": "atacado_ceasa",
        "E4": "industria", "E5": "varejo"}
# N transação provada, O oferta firme, F fonte pública, D declarado/informado
EVIDENCIAS = {"N": "transacao_provada", "O": "oferta_firme",
              "F": "fonte_publica", "D": "declarado"}
FORCA_EVIDENCIA = {"N": 4, "O": 3, "F": 2, "D": 1}


def _canonico(obj) -> str:
    def conv(v):
        if isinstance(v, Decimal):
            return {"__decimal__": str(v)}
        raise TypeError(type(v).__name__)
    return json.dumps(obj, sort_keys=True, ensure_ascii=False,
                      separators=(",", ":"), default=conv)


@dataclass(frozen=True)
class Observacao:
    id: str
    produto_slug: str
    praca_codigo: str
    uf: str
    regiao: str
    elo: str
    qualidade: str
    unidade_declarada: str
    preco_unitario_declarado: Decimal
    quantidade: Decimal
    tipo_evidencia: str
    grupo_independente: str
    informante_pseudonimizado: str
    data_evento: str  # ISO 8601, data do evento (não do envio)
    fonte_codigo: str = ""
    permissao_uso: str = ""
    # Conversão de embalagem só com fator documentado (qtd. canônica por
    # unidade declarada) + prova. Sem isso, não normaliza.
    fator_documentado: Decimal | None = None
    prova_conversao: str = ""
    # Bloco de intenção futura: separado, fora do cálculo de preço.
    intencao_tipo: str = ""  # ex.: intencao_venda, intencao_compra
    intencao_preco: Decimal | None = None
    intencao_quantidade: Decimal | None = None
    # Covariáveis publicadas ao lado, nunca ajustam preço em silêncio.
    clima: dict = field(default_factory=dict)
    versao_de: str | None = None
    hash_anterior: str = ""
    hash: str = ""

    def conteudo(self) -> dict:
        d = {k: getattr(self, k) for k in self.__dataclass_fields__ if k != "hash"}
        return d

    def calcular_hash(self) -> str:
        return hashlib.sha256(
            (self.hash_anterior + _canonico(self.conteudo())).encode("utf-8")
        ).hexdigest()

    def selada(self, hash_anterior: str = "") -> "Observacao":
        obs = replace(self, hash_anterior=hash_anterior, hash="")
        return replace(obs, hash=obs.calcular_hash())

    def verificar_hash(self) -> bool:
        return bool(self.hash) and self.hash == self.calcular_hash()


class LivroObservacoes:
    """Registro append-only: cada observação encadeia no hash da anterior."""

    def __init__(self):
        self._itens: list[Observacao] = []

    def adicionar(self, obs: Observacao) -> Observacao:
        anterior = self._itens[-1].hash if self._itens else ""
        selada = obs.selada(anterior)
        self._itens.append(selada)
        return selada

    def corrigir(self, obs_original: Observacao, nova: Observacao) -> Observacao:
        """Correção é versão nova ligada à anterior; a antiga permanece."""
        return self.adicionar(replace(nova, versao_de=obs_original.id))

    @property
    def itens(self) -> tuple[Observacao, ...]:
        return tuple(self._itens)

    def verificar_cadeia(self) -> bool:
        anterior = ""
        for obs in self._itens:
            if obs.hash_anterior != anterior or not obs.verificar_hash():
                return False
            anterior = obs.hash
        return True
