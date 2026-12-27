"""Parâmetros versionados do motor. Mudar parâmetro é revisão de metodologia."""
from dataclasses import dataclass, field
from decimal import Decimal

VERSAO_METODOLOGIA = "motor-v0-2026-12-27"
VERSAO_CODIGO = "0.1.0"


@dataclass(frozen=True)
class Parametros:
    # Pesos por estrato de evidência: HIPÓTESE inicial dos textos (70/20/5/5),
    # a calibrar em competição fora da amostra. Não é verdade empírica.
    pesos_estratos: dict = field(default_factory=lambda: {
        "N": Decimal("0.70"), "O": Decimal("0.20"),
        "F": Decimal("0.05"), "D": Decimal("0.05"),
    })
    rotulo_pesos: str = "hipotese_70_20_5_5_a_calibrar"
    # Mínimos por nível de suficiência A-E (grupos independentes por estrato).
    # Ponto de partida dos textos; calibração por produto/mercado é pendência.
    minimos: dict = field(default_factory=lambda: {
        "A": {"N": 5, "total": 8},
        "B": {"N": 3, "O": 3, "total": 8},
        "C": {"O": 3, "F": 2, "total": 6},
        "D": {"total": 3},
    })
    uso_permitido: dict = field(default_factory=lambda: {
        "A": "candidato_a_liquidacao_financeira",
        "B": "referencia_comercial",
        "C": "referencia_indicativa",
        "D": "inteligencia_de_mercado",
        "E": "suspensao",
    })
    cobertura_minima_parcial: Decimal = Decimal("0.80")
    teto_alimento: Decimal = Decimal("0.15")
    teto_regiao: Decimal = Decimal("0.25")
    base_pontos: Decimal = Decimal("1000")
    desvio_extremo_pct: Decimal = Decimal("0.20")
    multiplicador_mad: Decimal = Decimal("3")
    influencia_maxima_grupo: Decimal = Decimal("0.05")

    def como_dict(self) -> dict:
        return {
            "pesos_estratos": {k: str(v) for k, v in sorted(self.pesos_estratos.items())},
            "rotulo_pesos": self.rotulo_pesos,
            "minimos": self.minimos,
            "cobertura_minima_parcial": str(self.cobertura_minima_parcial),
            "teto_alimento": str(self.teto_alimento),
            "teto_regiao": str(self.teto_regiao),
            "base_pontos": str(self.base_pontos),
        }
