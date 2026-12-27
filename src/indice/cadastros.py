"""Carrega cadastros versionados (produtos e praças). Somente leitura."""
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]


def carregar_produtos(caminho: Path | None = None) -> dict[str, dict]:
    caminho = caminho or RAIZ / "data" / "produtos.json"
    dados = json.loads(caminho.read_text(encoding="utf-8"))
    return {p["slug"]: p for p in dados["produtos"]}


def carregar_pracas(caminho: Path | None = None) -> dict[str, dict]:
    caminho = caminho or RAIZ / "data" / "pracas.json"
    dados = json.loads(caminho.read_text(encoding="utf-8"))
    return {p["codigo"]: p for p in dados["pracas"]}
