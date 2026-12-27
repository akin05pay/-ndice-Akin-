#!/usr/bin/env python3
"""Valida o registro de praças v0 (data/pracas.json). Só biblioteca padrão.

Confere: 27 UFs cobertas, códigos únicos e bem-formados, região coerente
com a UF, tipos de fonte por elo presentes e status estrutural honesto
(nenhuma praça se declara validada sem rede real).
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

REGIAO_POR_UF = {
    **{uf: "Norte" for uf in "AC AP AM PA RO RR TO".split()},
    **{uf: "Nordeste" for uf in "AL BA CE MA PB PE PI RN SE".split()},
    **{uf: "Centro-Oeste" for uf in "DF GO MT MS".split()},
    **{uf: "Sudeste" for uf in "ES MG RJ SP".split()},
    **{uf: "Sul" for uf in "PR RS SC".split()},
}
TIPOS = {"capital", "polo_agro", "polo_regional", "polo_extrativo"}
CODIGO_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def validar(caminho: Path) -> list[str]:
    try:
        dados = json.loads(caminho.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return [f"arquivo não encontrado: {caminho}"]
    except json.JSONDecodeError as exc:
        return [f"JSON inválido em {caminho}: {exc}"]
    erros: list[str] = []
    pracas = dados.get("pracas")
    if not isinstance(pracas, list):
        return ["campo 'pracas' ausente ou não é uma lista"]
    if dados.get("total_pracas") != len(pracas):
        erros.append("'total_pracas' difere da lista")
    codigos = [p.get("codigo") for p in pracas if isinstance(p, dict)]
    duplicados = [c for c, n in Counter(codigos).items() if n > 1]
    if duplicados:
        erros.append(f"códigos duplicados: {sorted(duplicados)}")
    ufs = set()
    for praca in pracas:
        rotulo = praca.get("codigo") or "praça sem código"
        if not CODIGO_RE.match(praca.get("codigo") or ""):
            erros.append(f"{rotulo}: código malformado")
        uf = praca.get("uf")
        ufs.add(uf)
        if REGIAO_POR_UF.get(uf) != praca.get("regiao"):
            erros.append(f"{rotulo}: região {praca.get('regiao')!r} incoerente com UF {uf!r}")
        if praca.get("tipo") not in TIPOS:
            erros.append(f"{rotulo}: tipo fora do enum: {praca.get('tipo')!r}")
        if praca.get("status") != "estrutura_a_validar_rede_real":
            erros.append(f"{rotulo}: status deve ser estrutura_a_validar_rede_real na v0")
        if not praca.get("justificativa"):
            erros.append(f"{rotulo}: justificativa vazia")
    faltando = set(REGIAO_POR_UF) - ufs
    if faltando:
        erros.append(f"UFs sem praça: {sorted(faltando)}")
    fontes = dados.get("tipos_fonte_por_elo") or {}
    for elo in ("E1", "E2", "E3", "E4", "E5"):
        if not fontes.get(elo):
            erros.append(f"tipos_fonte_por_elo sem fontes para {elo}")
    return erros


def main() -> int:
    caminho = (Path(sys.argv[1]) if len(sys.argv) > 1
               else Path(__file__).resolve().parent.parent / "data" / "pracas.json")
    erros = validar(caminho)
    if erros:
        print(f"FALHOU: {len(erros)} problema(s) em {caminho}")
        for erro in erros:
            print(f"  - {erro}")
        return 1
    dados = json.loads(caminho.read_text(encoding="utf-8"))
    pracas = dados["pracas"]
    print(f"OK: {caminho}")
    print(f"  praças: {len(pracas)} em {len({p['uf'] for p in pracas})} UFs")
    for regiao, n in Counter(p["regiao"] for p in pracas).most_common():
        print(f"  {regiao}: {n}")
    print("  status: estrutura a validar com Léo e rede real (sem dado de preço)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
