# Índice AKIN — Taxonomia e modelo de dados

Documento de desenho preparado em 26/12/2026 para discussão no repositório `-ndice-Akin-`, publicado com aprovação do Léo.

**Como ler as marcações**

- **[Léo]** = decisão ou texto do Léo (Documento 0.1, Nota Técnica 0.2 ou fala de 26/12/2026).
- **[Proposta]** = desenho desta proposta, para aprovar, riscar ou ajustar.

---

## 1. A decisão que manda no desenho

> **[Léo, 26/12/2026]** “Não tem primeiro, tem todos.” Todos os produtos de uma vez, separados por região, por praça e por tipo — legume, fruta, hortifruti, cereal, grão etc. — indicando se já têm cotação em algum mercado/bolsa, com atualizações intensas e presença forte de descoberta/busca: quando alguém procura o preço de um alimento, a resposta tem que estar lá, como o mapa que aparece antes mesmo do Enter.

Consequências diretas **[Proposta]**:

1. **Nada de piloto de produto único.** A arquitetura nasce genérica: o mesmo cadastro, a mesma coleta e o mesmo cálculo servem para qualquer produto × praça. Produto novo entra como linha de cadastro, não como projeto novo.
2. **Todos entram no mapa desde o dia um; nem todos publicam preço desde o dia um.** Cada célula (produto × praça) existe na taxonomia e na página pública desde o início, mas só publica preço quando tiver evidência suficiente; sem amostra, **suspende e mostra que suspendeu** — regra de honestidade da Nota Técnica 0.2 **[Léo]**. “Todos” é cobertura do mapa, não invenção de preço.
3. **Separação é a interface.** Região, praça, tipo, qualidade, unidade e status de cotação não são enfeite: são as chaves de navegação, de busca e de cálculo.
4. **Atualização intensa com rótulo honesto.** Série diária de observação alimentando o índice mensal oficial (seção 6), cada número com data, fonte e nível de evidência visíveis.

---

## 2. Taxonomia

### 2.1 Categorias e subcategorias **[Proposta, a partir dos tipos citados pelo Léo]**

A taxonomia tem três níveis: **categoria → subcategoria → produto** (e, dentro do produto, **especificação**: variedade, classe, calibre — seção 3.4). Um produto tem uma categoria principal; usos alternativos viram etiquetas (*tags*), nunca uma segunda categoria, para não duplicar célula nem peso.

| Código | Categoria | Subcategorias |
|---|---|---|
| `GRA` | Grãos e cereais | cereais (arroz, milho, trigo, aveia, sorgo); leguminosas de grão (feijão, soja, grão-de-bico, lentilha, ervilha) |
| `RAI` | Raízes e tubérculos | raízes (mandioca, batata-doce, inhame, cará); tubérculos (batata, batata-baroa/mandioquinha) |
| `HOR` | Hortifruti | frutas (banana, manga, abacate, laranja, mamão, maçã, uva, melancia, abacaxi, limão); legumes (tomate de mesa, cebola, cenoura, abóbora, pimentão, pepino, berinjela); verduras/folhosas (alface, couve, cheiro-verde, espinafre) |
| `PRO` | Proteínas animais, leite e ovos | leite e derivados frescos (leite cru, leite pasteurizado); ovos (branco, vermelho, caipira); carnes e pescado (frango, suíno, bovino, peixe) — fora da cesta inicial, dentro do mapa |
| `DER` | Processados e derivados | féculas e farinhas (fécula de mandioca, farinha de mandioca, fubá); polpas e concentrados (polpa de açaí, tomate industrial/concentrado); óleos, açúcar e café beneficiado |
| `EXT` | Extrativismo e floresta | frutos extrativos (açaí fruto, castanha-do-pará, cupuaçu, buriti, pequi); cacau e outros cultivos perenes de origem florestal/agroflorestal |

Regras da taxonomia **[Proposta]**:

- **Produto ≠ especificação.** “Banana” é produto; “banana Prata, caixa de 20 kg, classe A” é especificação. Variedades não se misturam até validação agronômica **[Léo, 0.2]**.
- **Derivado não substitui o in natura.** Fécula não é mandioca; tomate industrial não é tomate de mesa; polpa de açaí não é fruto de açaí **[Léo, 0.2]**. Cada um é produto próprio, ligado ao produto de origem por relação `derivado_de`.
- **Categoria serve para subíndice e navegação**, não para forçar peso: os subíndices por grupo já estavam previstos nos textos **[Léo, 0.1]**, sem composição definida; aqui eles ganham definição natural — um subíndice por categoria e um por macrorregião, calculados com as mesmas regras do índice amplo **[Proposta]**.

### 2.2 A cesta dos textos + açaí, classificada

Cesta inicial de 12–15 produtos **[Léo, 0.1]** mais o açaí, foco declarado do Léo para a futura corretora e fora dos textos **[Léo, conversa]**. A coluna “cotação” responde à pergunta do Léo — *já tem cotação em algum mercado/bolsa?* — e deve ser conferida produto a produto antes de virar afirmação pública **[Proposta]**.

| Produto | Categoria | Subcategoria | Unidade canônica **[Proposta]** | Já tem cotação formal? |
|---|---|---|---|---|
| Arroz | `GRA` | cereal | R$/kg (beneficiado) e R$/saca 60 kg (em casca) — séries separadas | Indicadores formais de mercado físico (ex.: Cepea/Esalq, Conab); sem futuro líquido de bolsa no Brasil hoje — **a confirmar** |
| Feijão | `GRA` | leguminosa de grão | R$/kg e R$/saca 60 kg | Só mercado físico e indicadores (Cepea, Conab, Ceasas); sem bolsa |
| Mandioca (raiz) | `RAI` | raiz | R$/kg e R$/t | Só mercado físico/indicadores regionais; sem bolsa |
| Leite | `PRO` | leite | R$/litro | Indicadores formais (Cepea) e mercado físico; derivativo de leite existe fora do Brasil (CME), sem liquidez local |
| Ovos | `PRO` | ovos | R$/dúzia e R$/caixa (30 dúzias) | Só mercado físico/indicadores (Cepea, Ceasas); sem bolsa |
| Batata | `RAI` | tubérculo | R$/kg e R$/saca 50 kg | Só mercado físico (Ceasas, Cepea); sem bolsa no Brasil |
| Tomate de mesa | `HOR` | legume | R$/kg e R$/caixa | Só mercado físico (Ceasas); sem bolsa |
| Cebola | `HOR` | legume | R$/kg e R$/saca | Só mercado físico (Ceasas, indicadores); sem bolsa no Brasil |
| Banana | `HOR` | fruta | R$/kg (caixa só com peso líquido comprovado **[Léo, 0.2]**) | Só mercado físico (Ceasas); sem bolsa |
| Manga | `HOR` | fruta | R$/kg e R$/caixa | Só mercado físico/exportação; sem bolsa |
| Abacate | `HOR` | fruta | R$/kg e R$/caixa | Só mercado físico/exportação; sem bolsa |
| Fécula de mandioca | `DER` | fécula | R$/kg e R$/saca 25 kg | Mercado físico industrial/indicadores; sem bolsa. Sem rótulo nas planilhas atuais **[Léo, 0.2]** |
| Tomate industrial | `DER` | concentrado/industrial | R$/kg entregue à indústria | Contrato direto com indústria; sem bolsa e sem preço público regular. Sem rótulo nas planilhas atuais **[Léo, 0.2]** |
| Cacau | `EXT` | cultivo perene | R$/kg (amêndoa) e R$/arroba | **Sim, bolsa internacional** (ICE Nova York/Londres) + mercado físico brasileiro; o preço local tem base própria (qualidade, praça, câmbio) |
| Açaí (fruto e polpa) | `EXT` / `DER` | fruto extrativo / polpa | R$/kg (fruto) e R$/kg ou R$/litro (polpa) — séries separadas | **Sem mercado formal nenhum**: preço local, sazonal, por praça — é exatamente o caso para o qual o Índice e, depois, a corretora existem **[Léo]** |

Leitura estratégica **[Proposta]**: a cesta é quase toda de produtos **sem bolsa** — é essa a tese (“alimentos ainda não negociados em bolsa” **[Léo, 0.1]**). O cacau é a exceção útil: tem referência internacional para conferir a base local. Produtos com bolsa brasileira líquida (milho, soja, café, boi gordo, açúcar, etanol) **não estão na cesta**, mas entram no mapa como categoria de comparação/etiqueta `tem_bolsa_br`, porque o usuário que busca preço vai comparar — e porque são a ponte natural para a mesa de trade **[Proposta]**.

---

## 3. Dimensões de separação

Toda observação e toda célula carregam estas dimensões. É por elas que se navega, se busca, se filtra e se calcula **[Proposta, sobre as dimensões pedidas pelo Léo]**.

### 3.1 Região e praça **[Léo: separar por região e por praça]**

Hierarquia geográfica, do maior para o menor:

```text
macrorregião (Norte, Nordeste, Centro-Oeste, Sudeste, Sul)
  → UF
    → praça (município / CEASA / polo produtor / porto / indústria)
      → ponto de coleta (quem informou, onde) — restrito, nunca público
```

- A **célula** é produto-especificação × praça **[Léo, 0.2, que usava UF de destino com uma praça escolhida por alimento e UF]**. **[Proposta]** Com “todos”, a célula desce para a praça de verdade desde o cadastro: UF e macrorregião viram agregações da célula, não substitutos dela. O teto de 25% por região **[Léo, 0.1]** continua valendo na cesta, com região = macrorregião e conferência também por UF.
- Cada praça tem cadastro próprio: município, UF, tipo (CEASA, polo produtor, cooperativa, indústria, porto, feira/atacado), coordenadas e fuso.
- Origem e destino são campos separados: preço “entregue na praça X, vindo da região Y” não é o mesmo preço de “retirado na origem Y” **[Léo, 0.2]**.

### 3.2 Tipo/categoria

Categoria e subcategoria da seção 2, mais etiquetas livres controladas: `cesta_basica`, `exportacao`, `industrial`, `organico`, `sazonal_forte`, `perecivel_curto`, `tem_bolsa_br`, `tem_bolsa_internacional`, `sem_mercado_formal` **[Proposta]**.

### 3.3 Status de cotação **[Léo: indicar se já tem cotação em mercado/bolsa]**

Campo obrigatório do produto, com quatro valores **[Proposta]**:

| Status | Significado | Exemplo |
|---|---|---|
| `bolsa_br` | Futuro/derivativo líquido em bolsa brasileira | milho, soja, café, boi (fora da cesta; mapa de comparação) |
| `bolsa_internacional` | Bolsa fora do Brasil; preço local tem base própria | cacau |
| `indicador_formal` | Sem bolsa, mas com indicador público reconhecido | arroz, leite, ovos (Cepea/Conab/Ceasas) |
| `so_fisico` / `sem_mercado` | Só negociação física local, ou nem mercado organizado existe | banana, tomate, açaí |

O status aparece na página do produto e decide a conversa: onde já há bolsa, o Índice mede a **base** (diferença entre praça e bolsa); onde não há, o Índice **é** a referência — e é onde a futura corretora pode criar o primeiro derivativo **[Proposta, coerente com o foco declarado do Léo]**.

### 3.4 Qualidade/classe e especificação

Variedade, classe/tipo, calibre/tamanho, ponto de maturação, umidade, padrão de beneficiamento — o que for a especificação comercial real daquele produto **[Léo, 0.2]**. Especificação diferente = célula diferente, até validação que autorize agregar.

### 3.5 Unidade e embalagem

Unidade de negociação original (caixa, saca, dúzia, litro, tonelada, lata, rasa), peso líquido comprovado da embalagem e **unidade canônica** de publicação (seção 2.2) **[Léo, 0.2]**. Conversão sem prova de peso não entra **[Léo, 0.2]**.

### 3.6 Modalidade e etapa da cadeia

- **Modalidade da evidência** **[Léo, 0.1/0.2]**: negócio fechado comprovado (`N`), oferta firme de venda (`O`), fonte pública (`F`), preço informado por participante verificado (`D`). Oferta de compra e previsão de safra ficam fora do preço, em análise separada **[Léo, 0.2]**.
- **Etapa**: produtor, beneficiador, atacado, indústria, varejo — séries próprias, nunca misturadas **[Léo, 0.2]**. A série principal dos textos é atacado, à vista, entregue na praça, entrega em 0–7 dias **[Léo, 0.2]**; prazo maior (ex.: 30 dias) é série separada.
- **Condições**: à vista/a prazo, frete incluso ou não, tributos, descontos — campos obrigatórios, porque preço sem condição não é comparável **[Léo, 0.2]**.

---

## 4. Modelo de dados

**[Proposta]** de esquema, traduzindo o cadastro mínimo da Nota Técnica 0.2 **[Léo]** para tabelas. Nomes em português, chaves estáveis e legíveis (o código do produto/praça aparece na URL pública — seção 7).

### 4.1 Cadastros-mestre

**`produto`**
`codigo` (ex.: `banana`, `acai-fruto`, `fecula-mandioca`) · `nome` · `categoria` · `subcategoria` · `unidade_canonica` · `status_cotacao` · `bolsa_referencia` (quando houver) · `derivado_de` (produto de origem, quando houver) · `etiquetas[]` · `na_cesta` (sim/não) · `descricao_publica`

**`especificacao`**
`codigo` · `produto_codigo` · `variedade` · `classe` · `calibre` · `embalagem` · `peso_liquido_kg` (comprovado) · `vigencia_inicio/fim` — especificação muda por versão, nunca por edição silenciosa.

**`praca`**
`codigo` (ex.: `ceasa-sp`, `belem-pa`, `vale-sao-francisco-ba`) · `nome` · `municipio` · `uf` · `macrorregiao` · `tipo` (ceasa/polo/cooperativa/industria/porto/atacado) · `latitude/longitude` · `fuso`

**`grupo_independente`** *(restrito; público só como contagem)*
`id_pseudonimizado` · `tipo` (produtor/cooperativa/atacadista/industria) · `vinculos_declarados[]` · `verificado_em` — a unidade de independência do cálculo: um grupo, um voto, pela sua evidência mais forte **[Léo, 0.2]**.

**`fonte`**
`codigo` · `nome` (Ceasa X, Conab, Cepea, Agrolink, Rede AKIN) · `tipo` (publica/rede/parceiro) · `permissao_uso` · `edicao_versao` · `limitacoes_conhecidas`

### 4.2 A célula

**`celula`** = `especificacao` × `praca` × `etapa` × `prazo_entrega` — a unidade que publica ou suspende.

Campos derivados, recalculados a cada fechamento **[Proposta]**:

- `estado`: `publicando` · `observacao` (série diária sem mínimos do oficial) · `suspensa_sem_amostra` · `suspensa_sem_fonte` · `em_cadastro`
- `metodo_vigente`: `principal` ou `inicial` **[Léo, 0.2]**
- `ultimo_preco_referencia`, `ultima_data_valida`, `cobertura_12m` (% de meses com preço válido — insumo do critério “qualidade dos dados” **[Léo, 0.2]**)

A célula existe no mapa desde o cadastro, mesmo suspensa: a página pública mostra “sem preço validado nesta praça ainda — última observação em …”, em vez de fingir que o produto não existe lá **[Proposta, decorrente do “todos” do Léo]**.

### 4.3 A observação de preço

**`observacao`** — um registro por evidência recebida, imutável; correção gera versão nova ligada à anterior **[Léo, 0.2]**:

| Bloco | Campos |
|---|---|
| Identidade | `id`, `celula_id`, `grupo_id` (pseudonimizado), `modalidade` (`N/O/F/D`) |
| Proveniência | `fonte_codigo`, `documento_hash`, `permissao_uso`, `recebido_em`, `canal` (formulário/API/planilha/boletim) |
| Mercadoria | `especificacao_codigo`, `quantidade`, `unidade_original`, `peso_liquido_comprovado_kg` |
| Mercado | `praca_destino`, `origem`, `etapa`, `prazo_entrega_dias`, `pagamento` (à vista/prazo) |
| Valor | `valor_total`, `frete_incluso` + `frete_valor`, `tributos_inclusos`, `descontos`, `moeda` |
| Tempo | `data_evento`, `fuso` (America/Sao_Paulo como padrão de fechamento **[Léo, 0.2]**) |
| Normalização | `preco_canonico` (R$/kg, R$/litro ou R$/dúzia), `fator_conversao`, `prova_conversao` |
| Validação | `estado` (válida/retida_extremo/rejeitada/duplicada), `motivo`, `validador`, `decidido_em` |

Normalização **[Léo, 0.2]**: valor entregue, com tributos e líquido de descontos, dividido pela quantidade líquida; frete só soma se estiver fora do preço e for verificável; caixa só converte com peso líquido comprovado.

### 4.4 Cálculo do Preço de Referência da célula **[Léo, 0.2]**

- Cada classe (`N`, `O`, `F`, `D`) entra pela **mediana dos grupos independentes**; cada grupo, pela mediana das suas observações válidas.
- **Método principal:** `P = 0,70·N + 0,20·O + 0,05·F + 0,05·D`, com mínimos por célula/mês de **N≥5, O≥3, F≥2, D≥3 grupos**.
- **Método inicial:** `P = 0,50·O + 0,30·F + 0,20·D`, mínimos **O≥3, F≥2, D≥3**.
- **Extremos:** sinalização por MAD ou desvio >20% da mediana; dado sinalizado fica retido para revisão documental, sem substituição pela mediana.
- **Transição e suspensão:** principal só após 3 meses consecutivos com todos os mínimos; variação sempre com o mesmo método nas duas pontas; **sem par válido, a célula suspende**; vedado repartir peso de classe ausente ou repetir preço.
- **Anti-manipulação:** operação contada uma vez, partes relacionadas excluídas, grupo reservado à evidência mais forte, republicações removidas de `F`, diagnóstico retirando um grupo por vez (revisão se o preço mexer >5%) **[Léo, 0.2]**.

**`preco_referencia`** (resultado, versionado):
`celula_id` · `periodo` (dia ou mês) · `metodo` · `preco` · `grupos_por_classe` · `observacoes_validas` · `cobertura` · `versao_metodologia` · `publicado_em` · `correcao_de` (quando houver)

### 4.5 Cesta, pesos e índice em pontos **[Léo, 0.1/0.2]**

- Pesos por seis critérios (produção 30%, valor econômico 20%, qualidade dos dados 20%, necessidade de proteção 15%, volume na Rede 10%, importância alimentar 5%), revisão trimestral, limites simultâneos de **15% por alimento e 25% por região**.
- Índice em pontos com **base 1.000**, variação mensal ponderada pelas células com par válido; faltando par para parte do peso, a regra dos textos suspende o resultado — tensão conhecida, registrada como pergunta na seção 8.
- Subíndices por categoria e por macrorregião **[Proposta]**, mesma fórmula, recorte declarado.

---

## 5. “Todos de uma vez” sem virar bagunça: ordem de construção

**[Proposta]** — arquitetura genérica primeiro, coleta entrando por fonte disponível, cada célula publicando ou suspendendo conforme a evidência. Não há produto-piloto; há **ondas de fonte**, que é diferente: a onda é da fonte de dados, não do produto.

1. **Cadastro-mestre completo (imediato).** Taxonomia, os 15 produtos, especificações conhecidas, praças prioritárias por produto (CEASAs e polos), status de cotação conferido. Critério de pronto: todo produto da cesta + açaí tem página, categoria, unidade canônica e praças cadastradas — mesmo sem nenhum preço ainda.
2. **Cálculo e testes sobre dado sintético.** Implementação versionada das fórmulas da 0.2 (mediana por grupo, extremos, transição, suspensão, pesos, limites) com os 14 cenários de consistência dos textos como suíte automatizada. Critério: qualquer pessoa reproduz o exemplo 1.000 → 1.009,3 e os bloqueios a partir do repositório.
3. **Coleta por fonte, em ondas.** Onda A: boletins públicos estruturados (CEASAs, Conab) para todos os produtos que eles cobrem — entram como classe `F`. Onda B: séries históricas já em mãos (planilhas Agrolink, com as duplicatas e divergências tratadas como manda a 0.2: preservar versões, não tirar média). Onda C: Rede AKIN — informantes verificados (`D`), ofertas firmes (`O`) e negócios comprovados (`N`), recrutados por praça e categoria, não por produto isolado. Nenhuma fonte entra sem permissão de uso registrada **[Léo, 0.2]**.
4. **Publicação em dois ritmos** (seção 6): páginas e API desde a Onda A, com rótulo de observação; índice mensal oficial só quando as células da cesta atingirem os mínimos e o histórico exigido pelos textos.
5. **Mesa de trade consome, não contamina.** A série diária alimenta simulação no ARM; quem calcula o índice não opera os bots — separação de funções desde o desenho **[Léo, 0.1/0.2]**.

O que “todos” **não** significa **[Proposta]**: publicar preço sem amostra, misturar especificações para encher célula, ou prometer data-base nacional antes de 12 meses de histórico da rede, como os textos exigem **[Léo, 0.2]**. A ambição é de cobertura; o freio é de evidência. Os dois juntos são a tese.

---

## 6. Frequências: diária de observação, mensal oficial

Os textos definem índice **mensal**, fechando às 18h do quinto dia útil seguinte ao mês **[Léo, 0.2]**. A mesa de trade e a descoberta/busca pedem ritmo diário **[Léo, conversa]**. **[Proposta]**: duas séries, um só dado:

| | Série diária de observação | Índice mensal oficial |
|---|---|---|
| O que é | Preço de referência diário por célula, com as observações do dia (janela móvel de 7 dias quando o dia é magro, declarada) | Fechamento mensal da cesta, em pontos, base 1.000 |
| Rótulo público | “Observação — não é o índice oficial”, com nº de grupos e classes por trás | “Índice AKIN”, com versão da metodologia e cobertura |
| Mínimos | Publica com o que houver, mostrando a amostra; sem observação, mostra suspensão e última data válida | Mínimos plenos da 0.2 por célula; sem par válido, suspende conforme os textos |
| Para que serve | Busca/descoberta, página do produto, simulação da mesa, recrutamento de informantes (“sua praça está sem preço”) | Crédito, proteção, contratos, imprensa, fundo |
| Relação | Matéria-prima: o fechamento mensal agrega as observações do mês civil, não a média dos diários | Consolida; correção mensal gera versão nova, nunca edição silenciosa |

Atualização intensa, então, é da **observação e da página** — todo dia, toda praça, com carimbo de data e evidência — sem inflar a série oficial para diária antes de ela ter amostra para isso **[Proposta]**.

---

## 7. Camada de descoberta: ser a resposta da busca

O Léo citou o exemplo de digitar “Whey Protein” e o Google já entregar praticamente um mapa antes do Enter **[Léo, 26/12/2026]**. Traduzindo para o Índice **[Proposta]**: quando alguém procurar “preço da banana em Belém”, “açaí preço hoje”, “cotação feijão praça”, a página do Índice tem que ser a resposta mais completa, fresca e citável. Isso não se promete — resultado de busca não está sob nosso controle —, mas se constrói:

1. **Uma página pública por célula e por produto.** URLs legíveis e estáveis a partir dos códigos do cadastro: `/preco/banana/belem-pa`, `/preco/acai-fruto/belem-pa`, `/produto/banana`, `/praca/ceasa-sp`, `/categoria/hortifruti-frutas`, `/regiao/norte`. Página de célula suspensa também existe e diz por quê — página vazia não ranqueia nem recruta informante; página honesta, sim.
2. **Conteúdo que responde antes do clique:** preço canônico (R$/kg) e na unidade de negociação (caixa/saca), variação 7/30 dias, data e hora da última observação, nº de grupos e classes de evidência, status de cotação (“sem bolsa — referência AKIN”), especificação e praça no título e no primeiro parágrafo.
3. **Dados estruturados** (schema.org `Dataset`/`Product`/`Offer` quando aplicável), metadados por página, sitemap gerado do cadastro (toda célula nova entra sozinha), e páginas de categoria/região como mapas navegáveis — o “mapa” do exemplo do Léo, em forma de site.
4. **API pública de leitura** com os mesmos dados das páginas (preço por célula, série diária, boletim mensal, metadados de cobertura), versionada e com limite de uso — é o que faz jornalista, cooperativa, fundo e a própria mesa consumirem a mesma fonte, citando a AKIN.
5. **Frescura de verdade:** atualização diária da observação com carimbo visível; nada de “atualizado hoje” sobre dado velho. Buscador e usuário punem frescura fingida — e a tese do Índice é justamente evidência.
6. **Conteúdo editorial ligado ao dado:** o blog AKIN Insights já publica quase diariamente; cada texto passa a linkar as páginas de produto/praça citadas, e cada página de produto linka os textos recentes daquele produto **[Proposta]**.
7. **Recrutamento embutido:** célula suspensa ou magra exibe convite para informante daquela praça/categoria — a descoberta vira canal de coleta da Rede, que é o gargalo real do índice **[Léo, 0.2]**.

Fora das páginas públicas, sempre: prova comercial, documento de negócio, dado pessoal de informante, observação individual identificável. Público é agregado, mediana e contagem — nunca a operação de alguém **[Léo, 0.2]**.

---

## 8. Perguntas restantes para o Léo (máx. 5)

1. **Açaí na cesta oficial ou só no mapa?** Ele entra já como produto do mapa e da observação; para a cesta em pontos, precisa de especificação fechada (fruto, polpa, tipo) e histórico — entra na cesta desde o desenho ou só quando atingir os mínimos?
2. **Série diária de observação com esse rótulo** (“não é o índice oficial”) está aprovada, ou o Léo prefere segurar a publicação diária até o mensal nascer?
3. **Suspensão total do mês** por um par faltante, como mandam os textos, ou publicação parcial com cobertura mínima declarada (ex.: ≥90% do peso) e regra pública para o restante?
4. **Praças iniciais por produto**: o cadastro nasce com todas as CEASAs e polos conhecidos, ou o Léo tem praças de relação própria (onde já conhece gente) para priorizar o recrutamento da Rede?
5. **Independência**: qual separação entre quem calcula o Índice e quem opera marketplace/mesa/bots a gente assume e declara publicamente desde o dia um?

---

## 9. Resumo em uma frase

**[Léo]** Todos os produtos, separados por região, praça e tipo, com status de cotação e atualização intensa. **[Proposta]** Arquitetura genérica e mapa completo desde o dia um; preço só onde houver evidência; observação diária para descoberta e mesa, índice mensal oficial para contrato e crédito — ambição de cobertura, freio de evidência.
