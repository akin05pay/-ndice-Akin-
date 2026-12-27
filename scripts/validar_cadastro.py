#!/usr/bin/env python3
"""Valida o cadastro-mestre de produtos do Índice AKIN.

Uso:
    python3 scripts/validar_cadastro.py [caminho/para/produtos.json]

Sem argumento, valida data/produtos.json ao lado da raiz do repositório.
Só biblioteca padrão. Sai com código 0 se estiver tudo certo e 1 com
mensagens claras se algo quebrar.
"""

import json
import re
import sys
from collections import Counter
from pathlib import Path

TOTAL_ESPERADO = 92

CATEGORIAS = {
    "GRA": "Grãos e cereais",
    "RAI": "Raízes e tubérculos",
    "HOR": "Hortifruti",
    "PRO": "Proteínas, leite e ovos",
    "DER": "Processados e derivados",
    "EXT": "Extrativismo e floresta",
}

STATUS_COTACAO = {
    "bolsa_nacional",
    "bolsa_internacional",
    "so_mercado_fisico",
    "sem_mercado_formal",
}

UNIDADES = {"kg", "litro", "dúzia", "cabeça", "arroba (15 kg)", "tonelada", "unidade"}

# Cesta dos textos do Léo (14 itens; banana entra nas duas variedades da fonte)
CESTA_ESPERADA = {
    "arroz", "feijao", "mandioca", "leite", "ovos", "batata", "tomate",
    "cebola", "banana-prata", "banana-nanica", "manga", "abacate",
    "fecula-de-mandioca", "tomate-industrial", "cacau",
}
FOCO_ESPERADO = {"acai"}

CAMPOS_OBRIGATORIOS = [
    "slug", "nomes", "categoria_codigo", "categoria", "subcategoria",
    "unidade_canonica", "status_cotacao", "bolsa_referencia",
    "cesta_indice", "foco", "derivado_de", "aliases",
    "categoria_original_fonte",
]

SLUG_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def validar(caminho: Path) -> list[str]:
    erros: list[str] = []

    try:
        dados = json.loads(caminho.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return [f"arquivo não encontrado: {caminho}"]
    except json.JSONDecodeError as exc:
        return [f"JSON inválido em {caminho}: {exc}"]

    produtos = dados.get("produtos")
    if not isinstance(produtos, list):
        return ["campo 'produtos' ausente ou não é uma lista"]

    if len(produtos) != TOTAL_ESPERADO:
        erros.append(
            f"contagem de produtos: esperado {TOTAL_ESPERADO}, encontrado {len(produtos)}"
        )
    if dados.get("total_produtos") != len(produtos):
        erros.append(
            f"'total_produtos' ({dados.get('total_produtos')}) difere da lista ({len(produtos)})"
        )

    slugs = [p.get("slug") for p in produtos if isinstance(p, dict)]
    duplicados = [s for s, n in Counter(slugs).items() if n > 1]
    if duplicados:
        erros.append(f"slugs duplicados: {sorted(duplicados)}")
    conjunto_slugs = set(slugs)

    for i, p in enumerate(produtos):
        rotulo = p.get("slug") or f"produto #{i}"
        if not isinstance(p, dict):
            erros.append(f"{rotulo}: registro não é um objeto")
            continue
        for campo in CAMPOS_OBRIGATORIOS:
            if campo not in p:
                erros.append(f"{rotulo}: campo obrigatório ausente: {campo}")

        slug = p.get("slug")
        if not isinstance(slug, str) or not SLUG_RE.match(slug):
            erros.append(f"{rotulo}: slug malformado: {slug!r}")

        nomes = p.get("nomes") or {}
        if not nomes.get("pt"):
            erros.append(f"{rotulo}: nome em português ausente")

        codigo = p.get("categoria_codigo")
        if codigo not in CATEGORIAS:
            erros.append(f"{rotulo}: categoria_codigo fora do enum: {codigo!r}")
        elif p.get("categoria") != CATEGORIAS[codigo]:
            erros.append(
                f"{rotulo}: categoria {p.get('categoria')!r} não bate com o código {codigo}"
            )
        if not p.get("subcategoria"):
            erros.append(f"{rotulo}: subcategoria vazia")

        if p.get("unidade_canonica") not in UNIDADES:
            erros.append(
                f"{rotulo}: unidade_canonica fora do enum: {p.get('unidade_canonica')!r}"
            )

        status = p.get("status_cotacao")
        if status not in STATUS_COTACAO:
            erros.append(f"{rotulo}: status_cotacao fora do enum: {status!r}")
        elif status in {"bolsa_nacional", "bolsa_internacional"}:
            if not p.get("bolsa_referencia"):
                erros.append(f"{rotulo}: status de bolsa sem bolsa_referencia")
        elif p.get("bolsa_referencia") is not None:
            erros.append(f"{rotulo}: bolsa_referencia preenchida sem status de bolsa")

        for flag in ("cesta_indice", "foco"):
            if not isinstance(p.get(flag), bool):
                erros.append(f"{rotulo}: {flag} deve ser booleano")

        derivado = p.get("derivado_de")
        if derivado is not None and derivado not in conjunto_slugs:
            erros.append(f"{rotulo}: derivado_de aponta para slug inexistente: {derivado!r}")

        aliases = p.get("aliases")
        if not isinstance(aliases, list) or len(aliases) != len(set(aliases)):
            erros.append(f"{rotulo}: aliases deve ser lista sem duplicatas")

    cesta = {p["slug"] for p in produtos if isinstance(p, dict) and p.get("cesta_indice")}
    if cesta != CESTA_ESPERADA:
        erros.append(
            f"cesta_indice diverge do esperado; faltando={sorted(CESTA_ESPERADA - cesta)} "
            f"sobrando={sorted(cesta - CESTA_ESPERADA)}"
        )
    foco = {p["slug"] for p in produtos if isinstance(p, dict) and p.get("foco")}
    if foco != FOCO_ESPERADO:
        erros.append(f"foco diverge do esperado; encontrado={sorted(foco)}")

    return erros


def main() -> int:
    if len(sys.argv) > 1:
        caminho = Path(sys.argv[1])
    else:
        caminho = Path(__file__).resolve().parent.parent / "data" / "produtos.json"

    erros = validar(caminho)
    if erros:
        print(f"FALHOU: {len(erros)} problema(s) em {caminho}")
        for erro in erros:
            print(f"  - {erro}")
        return 1

    dados = json.loads(caminho.read_text(encoding="utf-8"))
    produtos = dados["produtos"]
    print(f"OK: {caminho}")
    print(f"  produtos: {len(produtos)} (slugs únicos e bem-formados)")
    for categoria, n in Counter(p["categoria"] for p in produtos).most_common():
        print(f"  categoria {categoria}: {n}")
    for status, n in Counter(p["status_cotacao"] for p in produtos).most_common():
        print(f"  status {status}: {n}")
    print(f"  cesta_indice: {sum(p['cesta_indice'] for p in produtos)} slugs (14 itens, banana nas 2 variedades)")
    print(f"  foco: {', '.join(p['slug'] for p in produtos if p['foco'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
