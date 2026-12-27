# Cadastro-mestre de produtos do Índice AKIN

O cadastro-mestre é a lista oficial de produtos do Índice: **todos os 92 produtos** do catálogo atual, classificados na taxonomia do Índice. É a partir dele que nascem células produto × praça, páginas públicas, coleta e cálculo. Decisão que manda no desenho, do Léo em 26/12/2026: *“não tem primeiro, tem todos”*.

Arquivos:

- [`data/produtos.json`](../data/produtos.json) — o cadastro, legível por máquina.
- [`data/produtos.schema.json`](../data/produtos.schema.json) — JSON Schema do cadastro.
- [`scripts/validar_cadastro.py`](../scripts/validar_cadastro.py) — validador (só biblioteca padrão do Python): `python3 scripts/validar_cadastro.py`.

## Origem dos 92

Os 92 produtos vêm do catálogo compartilhado pelos códigos atuais da AgroDeri, lidos somente leitura em 26/12/2026:

| Fonte | Arquivo | O que deu |
|---|---|---|
| `akin05pay/Agroderi-markets` (broker) | `src/lib/products.ts` | Slugs estáveis, nomes em português/inglês/espanhol e a categoria original de cada produto |
| `akin05pay/Agroderi-marketplace` (store) | `produtos.json` | Conferência independente de slugs e nomes em português |

Conferência entre as fontes: **os mesmos 92 slugs, na mesma ordem, sem duplicata e sem produto a mais ou a menos em nenhuma das duas.** As divergências são só de grafia do nome em português em 7 casos (ex.: “Banana-prata” × “Banana prata”, “Cana” × “Cana-de-açúcar”, “Biológicos” × “Insumos biológicos”); o nome do Markets ficou como nome principal e a grafia do marketplace entrou em `aliases`. Nenhum produto foi inventado fora dos 92 da fonte.

Separações que a fonte já fazia certo e foram preservadas: banana prata × banana nanica, tomate de mesa × tomate industrial, fécula × farinha de mandioca, milho verde × milho grão.

## Como foram classificados

Cada produto ganhou, sobre o slug e os nomes da fonte:

- **Categoria e subcategoria** da taxonomia do Índice (`GRA`, `RAI`, `HOR`, `PRO`, `DER`, `EXT`), substituindo as categorias originais dos dois repos — a categoria original ficou registrada em `categoria_original_fonte` para rastreabilidade.
- **Unidade canônica** de publicação: `kg` para a maioria; `litro` (leite, etanol, óleo de soja), `dúzia` (ovos), `cabeça` (animal vivo), `arroba (15 kg)` (boi gordo), `tonelada` (fertilizantes) e `unidade` (sementes e biológicos, genéricos demais para unidade física única — ver revisão abaixo). Caixa/saca só convertem com peso líquido comprovado, como manda a Nota Técnica 0.2.
- **Status de cotação**, respondendo à pergunta do Léo — *já tem cotação em algum mercado/bolsa?*:
  - `bolsa_nacional` — futuro/derivativo em bolsa brasileira;
  - `bolsa_internacional` — bolsa fora do Brasil, com base local própria;
  - `so_mercado_fisico` — só negociação física e indicadores públicos (Ceasas, Cepea, Conab);
  - `sem_mercado_formal` — nem mercado organizado existe; é onde o Índice vira a referência.
  - Quando há bolsa, `bolsa_referencia` diz qual. A classificação é proposta fundamentada e precisa de conferência produto a produto antes de virar afirmação pública.
- **Flags `cesta_indice` e `foco`** (abaixo), **`derivado_de`** quando o produto deriva de outro do cadastro (fécula/farinha ← mandioca; farelo/óleo ← soja; açúcar/etanol ← cana; tomate industrial ← tomate) e **`aliases`** para busca.

### Contagens por categoria

| Código | Categoria | Produtos |
|---|---|---:|
| `HOR` | Hortifruti (frutas 22, legumes 15, verduras e flores 5) | 42 |
| `GRA` | Grãos e cereais | 14 |
| `PRO` | Proteínas, leite e ovos | 12 |
| `DER` | Processados e derivados (inclui 3 insumos) | 10 |
| `EXT` | Extrativismo e floresta (inclui culturas industriais) | 8 |
| `RAI` | Raízes e tubérculos | 6 |
| | **Total** | **92** |

### Contagens por status de cotação

| Status | Produtos | Leitura |
|---|---:|---|
| `so_mercado_fisico` | 73 | A imensa maioria: preço existe, referência pública auditável é que falta |
| `bolsa_internacional` | 10 | Cacau, algodão, trigo, aveia, canola, cevada, farelo e óleo de soja, açúcar, dendê |
| `bolsa_nacional` | 5 | Café, milho, soja, boi gordo, etanol |
| `sem_mercado_formal` | 4 | Açaí, tomate industrial, sementes, insumos biológicos |

## Cesta do Índice e foco

A cesta dos textos de metodologia (14 itens) está toda nos 92 e marcada com `cesta_indice: true` — são **15 slugs**, porque a banana da cesta existe na fonte nas duas variedades, e variedade não se mistura:

`arroz`, `feijao`, `mandioca`, `leite`, `ovos`, `batata`, `tomate`, `cebola`, `banana-prata`, `banana-nanica`, `manga`, `abacate`, `fecula-de-mandioca`, `tomate-industrial`, `cacau`.

O **açaí** (`acai`) está marcado com `foco: true` e `cesta_indice: false`: é o foco declarado do Léo para a futura corretora, não aparece nos textos da cesta, e a pergunta “entra na cesta oficial ou só no mapa?” continua aberta. No cadastro ele é produto de extrativismo, unidade `kg`, status `sem_mercado_formal` — o caso extremo da tese.

## Lacunas conhecidas

- **Sem preço no snapshot atual:** açaí, fécula de mandioca e tomate industrial têm cadastro, mas zero referências de preço no snapshot regional compartilhado por store e broker (1.569 linhas, 24 produtos vazios). Justamente três produtos centrais da tese — o gargalo é dado primário, não cadastro.
- **Especificação ainda não é entidade:** variedade/classe/calibre vivem hoje no slug (banana-prata, laranja-pera) ou em texto livre nas fontes. O próximo degrau é o cadastro de especificações da taxonomia.
- **Praça ainda não é entidade neste cadastro:** região/praça entra na célula produto × praça; este documento cadastra só o produto.
- **Status de cotação a conferir:** a classificação de bolsa é proposta; contratos nascem e morrem (ex.: açúcar e soja têm frentes em mais de uma bolsa) e precisam de revisão antes de publicação como fato.

## Produtos fronteiriços — revisão do Léo

Classificação é proposta; estes merecem o olho do Léo:

- **Insumos** (`fertilizantes`, `sementes`, `biologicos`): não são alimentos. Ficaram em `DER`/insumos para não inventar uma sétima categoria, mas talvez mereçam categoria própria ou sair do mapa do Índice e viver só no marketplace.
- **Culturas industriais** (`algodao`, `cana`, `erva-mate`, `dende`, `mamona`, `azevem`): ficaram em `EXT` junto do extrativismo; alternativa é uma categoria “industriais e florestais” separada do extrativismo de verdade (açaí, cacau).
- **Café** (`cafe`): ficou em `GRA` como grão; a taxonomia cita “café beneficiado” em `DER`. Se o slug é café beneficiado (saca de 60 kg), muda para `DER`.
- **Mel** (`mel`): ficou em `PRO` com leite e ovos, como na fonte; pode ir para `EXT` como produto da floresta/apicultura.
- **Cenoura e beterraba**: raízes botanicamente, mas ficaram em `HOR`/legumes, seguindo a taxonomia e o uso comercial em Ceasa. **Alho** idem.
- **Pecuária genérica × específica:** `bovinos` convive com `boi-gordo` e `bezerro`; `aves` convive com `frango`. São produtos distintos na fonte e foram mantidos, mas a especificação precisa deixar claro o que cada um mede para não duplicar célula nem peso.
- **Dendê** (`dende`): status `bolsa_internacional` pela referência do óleo de palma (Bursa Malaysia), que é o derivado, não o fruto/cacho negociado no Brasil. Se a régua for “bolsa do próprio produto”, vira `so_mercado_fisico`.

## Como adicionar um produto novo

1. Escolha um slug estável, minúsculo e sem acento (`^[a-z0-9]+(-[a-z0-9]+)*$`); slug publicado não muda — correção de nome vai em `nomes`/`aliases`, nunca no slug.
2. Preencha nomes (pt obrigatório; en/es quando houver), categoria/subcategoria da taxonomia, unidade canônica, status de cotação com `bolsa_referencia` se houver bolsa, flags, `derivado_de` e aliases de busca.
3. Se for variedade de produto existente, avalie antes se é produto novo ou especificação do existente — variedade não se mistura, mas também não se duplica sem necessidade.
4. Atualize `total_produtos`, rode `python3 scripts/validar_cadastro.py` e só então proponha a mudança. O validador confere contagem, slugs únicos e bem-formados, campos obrigatórios, enums de categoria/status/unidade, cesta e foco presentes.
5. Produto novo entra no mapa desde o cadastro; preço só publica quando a célula tiver evidência suficiente. Sem amostra, suspende e mostra que suspendeu.
