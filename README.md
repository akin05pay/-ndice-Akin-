# Índice AKIN

Repositório de discussão e construção da metodologia do **Índice AKIN** — referência brasileira de preços de alimentos reais fora da bolsa, a partir do preço da realidade do agricultor: produto, praça, qualidade, unidade e evidência.

## Estado

- **Fase experimental.** Tese e fórmula estão nos textos de metodologia (Documento 0.1 e Nota Técnica 0.2); ainda não há preço validado nem série oficial publicada.
- O que falta é dado primário com dono, praça e prova: rede de informantes, coleta auditável e cálculo reproduzível.
- Este repositório nasce em 26/12/2026, do zero, para discutir metodologia antes de código — e depois virar a casa da coleta, do cálculo e da publicação.

## Comece por aqui

- [`docs/sintese-textos-indice-akin.md`](docs/sintese-textos-indice-akin.md) — síntese dos textos de metodologia: o que já está definido, o que falta decidir e a proposta de caminho em degraus.
- [`docs/taxonomia-e-modelo-de-dados.md`](docs/taxonomia-e-modelo-de-dados.md) — taxonomia de todos os produtos (região, praça, tipo, status de cotação em bolsa) e modelo de dados da célula produto × praça.
- [`docs/cadastro-mestre.md`](docs/cadastro-mestre.md) — o cadastro-mestre dos 92 produtos: origem, classificação, contagens, cesta e foco, lacunas e como adicionar produto novo. Dados em [`data/produtos.json`](data/produtos.json) (schema em [`data/produtos.schema.json`](data/produtos.schema.json)); confira com `python3 scripts/validar_cadastro.py`.
- [`docs/oraculo-descentralizado-modelo-heterodoxo.md`](docs/oraculo-descentralizado-modelo-heterodoxo.md) — o modelo heterodoxo: oráculo descentralizado com rede diária de agricultores e cooperativas, índices por elo da cadeia (produtor, atravessador, CEASA, varejo), spreads negociáveis, dispersão como volatilidade do físico, perecibilidade e clima.
- [`docs/motor-de-calculo.md`](docs/motor-de-calculo.md) — desenho do motor de cálculo: pipeline da observação ao índice em pontos, medianas por estrato de evidência com peso fixo, suspensão sem amostra, dispersão, spreads, auditoria e testes.
- [`docs/motor-de-calculo-codigo-v0.md`](docs/motor-de-calculo-codigo-v0.md) — o motor em código (v0, só biblioteca padrão): observação imutável com hash, validação, normalização com fator documentado, célula com nível de suficiência A–E, agregações, cesta com tetos, índice integral/parcial/contratual, publicação rotulada e auditoria reproduzível. Rode `python3 scripts/simular_motor.py` (cenários sintéticos) e `python3 -m unittest discover -s tests`. Registro de praças v0 em [`data/pracas.json`](data/pracas.json) (48 praças, 27 UFs, estrutura a validar com a rede real), confira com `python3 scripts/validar_pracas.py`. Nenhum preço oficial é declarado por este código.

## Perguntas abertas

1. Frequência: índice mensal (textos atuais) e série diária para a mesa de trade desde já?
2. Primeiro produto e praça para validar a coleta — e o açaí entra na cesta?
3. Série de observação com fonte pública, rotulada como não-oficial, enquanto a rede de informantes nasce?
4. Separação entre quem calcula o índice e quem opera marketplace e mesa de trade.

## Princípios

- Negócio comprovado vale mais que oferta; oferta firme vale mais que opinião.
- Sem amostra mínima, sem preço: suspender é melhor que inventar.
- Metodologia pública, cálculo reproduzível, correções com trilha.
- Documento confidencial, dado pessoal de informante e prova comercial não entram neste repositório público.
