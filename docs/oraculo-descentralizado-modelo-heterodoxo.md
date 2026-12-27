# Índice AKIN — Oráculo descentralizado de preços: o modelo heterodoxo

Documento de desenho preparado em 26/12/2026 para discussão no repositório `-ndice-Akin-`, a partir da visão detalhada pelo Léo em áudio nessa data, publicado com aprovação do Léo.

**Como ler as marcações**

- **[Léo]** = visão, decisão ou texto do Léo (áudio de 26/12/2026, Documento 0.1, Nota Técnica 0.2 ou falas registradas).
- **[Proposta]** = desenho desta proposta, para aprovar, riscar ou ajustar.
- Número em exemplo é **ilustrativo** quando dito; nenhum número novo aqui é fato medido.

---

## 1. Tese em uma página

> **[Léo, 26/12/2026]** “Nós pensamos inicialmente construir um oráculo descentralizado de preços e convidar diariamente todos os agricultores familiares cadastrados no governo, nas cooperativas, para todos os dias irem passando esses preços. (…) existe uma grande hierarquia de atravessadores nesse mercado. O preço do produtor é diferente do preço que chega no CEASA, que é diferente do preço que chega no supermercado. (…) precisamos construir um modelo completamente heterodoxo, baseado no que há de mais sofisticado hoje na estruturação de derivativos voltados a índices, pensando em produtos altamente perecíveis, que apenas com um raio de sol diferente, gradação, ou chuva, ou vento, pode influenciar a cadeia inteira durante uma safra inteira. (…) para irmos logo para o mercado quantitativo, e sendo capa de notícia em todo lugar.”

**[Proposta]** A tese, traduzida para desenho, tem cinco afirmações:

1. **O preço físico brasileiro de alimento sem bolsa não é um número; é uma estrutura.** Ele muda por elo da cadeia (produtor, cooperativa/atravessador, CEASA, varejo), por praça, por qualidade, por prazo e por disponibilidade. Um índice que achata isso numa média nacional destrói justamente a informação que o mercado precisa. O oráculo AKIN publica a estrutura, não só o nível.
2. **Quem sabe o preço é quem está na cadeia.** Não existe tela central para açaí, banana, tomate, fécula. A fonte primária é distribuída por natureza — agricultor, cooperativa, atravessador, box de CEASA, comprador. “Descentralizado” aqui não é enfeite cripto: é a descrição honesta de onde o dado nasce. O trabalho do oráculo é transformar relato distribuído em referência auditável, sem fingir que virou bolsa.
3. **A dispersão é sinal, não ruído.** Quando produtores da mesma praça reportam preços muito diferentes, isso pode ser custo idiossincrático (fertilizante, quebra, pesticida **[Léo]**), qualidade, urgência de vender perecível ou manipulação. O modelo separa essas causas em vez de escondê-las atrás de uma média — e publica a dispersão como a volatilidade realizada do mercado físico.
4. **O spread entre elos é o objeto econômico.** A diferença produtor → CEASA → varejo contém frete, perda, tributo, financiamento, risco e margem. Medir cada elo e cada spread, diariamente, cria o que hoje não existe: basis negociável, hedge para quem está em cada ponta e evidência pública de onde o valor fica na cadeia.
5. **Derivativo vem depois da referência, mas o desenho nasce junto.** Contrato sobre índice só é sério se a liquidação for contra uma série com metodologia pública, amostra mínima, suspensão honesta e trilha de correção **[Léo, 0.2]**. Desenhar o oráculo já pensando em liquidação — média de período, fallback, limite, circuit breaker — é o que separa “site de preços” de infraestrutura de mercado quantitativo.

### Por que não é um índice de bolsa comum

Índice de bolsa pressupõe negociação centralizada, preço único por instante, ativo fungível e liquidação contra o próprio mercado que gerou o preço. Aqui é o contrário: negociação bilateral e dispersa, ativo heterogêneo (variedade, classe, calibre, umidade), preço por elo e praça, e nenhum mercado central para arbitrar. **[Proposta]** Por isso a unidade do oráculo não é o “preço do produto”, e sim a **célula**: produto-especificação × praça × elo × prazo — a mesma célula da taxonomia já desenhada, agora com o elo promovido a dimensão de primeira classe.

### Por que não é um oráculo cripto comum

Oráculo cripto típico copia um preço que já existe numa exchange e resolve o problema de transporte (trazer o número para dentro do contrato) com assinatura e mediana de nós. Aqui o preço **não existe** antes do oráculo: ele precisa ser produzido por coleta, normalização, hierarquia de evidência e governança. **[Proposta]** A descentralização relevante é a da **coleta e da verificação** — muitos informantes independentes, nenhum capaz de mover a referência sozinho — e não necessariamente a da computação. Se um dia houver liquidação on-chain, ela consome esta referência; a referência não depende dela para existir.

---

## 2. Arquitetura em camadas da cadeia: um índice por elo, spreads como objeto

### 2.1 Os elos **[Léo: produtor ≠ CEASA ≠ supermercado]**

**[Proposta]** Cinco elos, cada um com série própria por célula. Nunca misturar elo no mesmo cálculo — regra que a Nota Técnica 0.2 já impunha para etapas **[Léo, 0.2]** e que aqui vira a espinha do modelo:

| Elo | Quem negocia | Preço típico | O que o preço carrega |
|---|---|---|---|
| **E1 — Produtor (porteira)** | Agricultor familiar, produtor, extrativista | Recebido na origem, retirado ou entregue no ponto de coleta | Custo de produção, urgência, disponibilidade local, poder de barganha baixo |
| **E2 — Agregação** | Cooperativa, associação, beneficiador, atravessador | Pago ao produtor / vendido ao atacado | Consolidação de volume, classificação, perda, frete curto, financiamento ao produtor |
| **E3 — Atacado/CEASA** | Boxista, atacadista, distribuidor | Atacado na praça de destino | Frete longo, quebra de transporte, oferta do dia na praça, concorrência entre origens |
| **E4 — Indústria/processamento** | Fecularia, indústria de polpa/concentrado, laticínio | Entregue à planta, por especificação industrial | Contrato, padrão de qualidade industrial, prazo de pagamento |
| **E5 — Varejo** | Supermercado, feira, varejão | Preço ao consumidor | Margem de varejo, perda de gôndola, promoção, custo de loja |

Cooperativa e atravessador ficam no mesmo elo funcional (agregação), mas com **tipo de agente distinto** no cadastro: a tese não é demonizar o atravessador nem romantizar a cooperativa — é medir quanto cada um cobra pelo serviço de agregar, classificar, financiar e transportar **[Proposta]**.

A série principal dos textos atuais — atacado, à vista, entregue na praça, 0–7 dias **[Léo, 0.2]** — vira, neste desenho, a série do elo E3. Ela continua sendo a âncora do índice mensal oficial; os demais elos nascem como séries de observação e amadurecem com a rede.

### 2.2 Spreads/basis entre elos

Para cada produto-especificação e praça de destino, publicar diariamente **[Proposta]**:

- **Basis de origem:** `E3(praça destino) − E1(região origem)` — quanto custa tirar o alimento da porteira e colocá-lo no atacado. Decompõe-se, quando houver dado, em frete + perda + tributos + margem de agregação. O resíduo não explicado é publicado como resíduo, não escondido.
- **Margem de agregação:** `E2(venda) − E2(compra ao produtor)` — o preço do serviço do intermediário, por tipo de agente (cooperativa × atravessador).
- **Margem de varejo:** `E5 − E3` — quanto a última milha adiciona.
- **Basis geográfico:** `E3(praça A) − E3(praça B)` para a mesma especificação — o sinal clássico de arbitragem física: se o spread supera frete + perda, produto deveria fluir de B para A. Quando não flui, há barreira (logística, informação, crédito) — e isso também é notícia e tese.
- **Basis de qualidade:** `classe A − classe B` na mesma praça/elo — o prêmio por gradação, que o Léo citou como variável que move a cadeia **[Léo]**.
- **Basis de prazo:** preço para entrega futura (30/60/90 dias) menos preço à vista — a curva a termo do físico, matéria-prima do futuro e do perpétuo.

Cada spread é uma série com amostra, dispersão e suspensão próprias. Spread sem os dois elos válidos no mesmo período **não publica** — subtrair preço de hoje de preço de semana passada fabrica basis falso **[Proposta]**.

### 2.3 Por que isso é negociável e é sinal econômico

- **Hedge por posição na cadeia:** o produtor quer travar E1; a indústria, E4; o atacadista, o basis E3−E1. Um índice único de atacado deixa o produtor com risco de basis enorme — que é exatamente a queixa histórica de hedge agrícola mal desenhado. Índices por elo permitem contrato para cada exposição **[Proposta]**.
- **Crédito com garantia de preço:** quem financia safra quer saber o preço na porteira daquela região, não a média nacional do CEASA. E1 por praça é o colateral informacional do crédito **[Léo, 0.1: crédito e proteção]**.
- **Política e imprensa:** “o tomate subiu no supermercado” é manchete fraca; “o tomate subiu no varejo, caiu na porteira e o spread de agregação dobrou em três praças” é capa de notícia com causa **[Léo: capa de notícia]**. O oráculo publica a decomposição, não só a variação.
- **Quant:** basis, dispersão e curva de prazo são séries com estrutura — reversão à média limitada por frete, sazonalidade, choque climático. É matéria-prima de estratégia que preço achatado não oferece (seção 6).

---

## 3. Rede de informantes: quem reporta, como entra, por que reporta certo

### 3.1 Quem reporta **[Léo: agricultores familiares e cooperativas, diariamente]**

**[Proposta]** Cinco classes de informante, espelhando os elos, cada uma reportando **o preço que ela mesma praticou ou ofertou**, nunca “o preço do mercado” em abstrato:

1. **Produtor/extrativista** (E1): preço recebido ou oferta firme de venda, quantidade disponível, qualidade.
2. **Cooperativa/associação** (E2): preço pago ao associado e preço de venda consolidado; pode reportar agregado dos associados com contagem, sem expor indivíduo.
3. **Atravessador/beneficiador** (E2): compra e venda, com especificação e destino.
4. **Atacadista/box de CEASA** (E3): preço de atacado do dia, origem da mercadoria, volume movimentado quando souber.
5. **Indústria e varejo** (E4/E5): preço entregue à planta; preço de gôndola por coleta própria ou parceria.

Fonte pública (boletim de CEASA, Conab, indicador formal) continua entrando como classe `F` **[Léo, 0.2]** — mas como **conferência e preenchimento**, não como substituto da rede. Hoje o que existe é snapshot de terceiros concentrado no Sul, com o Norte quase ausente e açaí sem preço; a rede é a correção estrutural disso, não um complemento cosmético.

### 3.2 Entrada e prova de existência sem expor dado pessoal

**[Léo]** Convidar os agricultores familiares **cadastrados no governo e nas cooperativas**. **[Proposta]** de como transformar isso em credenciamento sem virar exposição:

- **Prova de existência, não dossiê público:** o informante prova que é agricultor/cooperado por um canal de verificação (cadastro governamental da agricultura familiar, vínculo cooperativo, ou atestado da cooperativa), e o oráculo guarda apenas o **resultado** da verificação, um identificador pseudonimizado e a praça/categoria de atuação. Nome, documento e localização exata da propriedade nunca vão para a página pública nem para o cálculo aberto.
- **Cooperativa como porta de entrada:** a cooperativa credencia e treina os associados, recebe o agregado e responde pela qualidade do lote de relatos. Isso reduz custo de aquisição e cria um responsável institucional por praça — sem transformar a cooperativa em dona do preço: o relato individual continua existindo por baixo do agregado, auditável sob sigilo.
- **Grupo independente é a unidade de voto** **[Léo, 0.2]**: família, empresa e cooperados sob mesma gestão econômica contam como um grupo para fins de mediana e mínimos. Dez relatos do mesmo grupo não valem dez.
- **Progressão de confiança:** informante novo entra como classe `D` (informado) com peso limitado; sobe de nível com histórico de relatos consistentes e, quando houver, prova de negócio (`N`). Ninguém nasce com poder de mover referência.

### 3.3 Frequência diária e janela de coleta

**[Léo]** Reportar **todos os dias**. **[Proposta]** operacional:

- **Janela diária fechada:** relatos do dia entram até um horário de corte por praça (fuso local), e a série de observação do dia publica depois do fechamento, com carimbo. Preço “de hoje” coletado amanhã é outro dado, rotulado pela data do evento, não pela data do envio.
- **Relato curto e estruturado:** produto-especificação (da lista da praça), elo, preço, unidade, quantidade disponível/negociada, qualidade, condição (à vista/prazo, frete incluso ou não). Formulário de poucos campos, canal simples (aplicativo, mensagem estruturada, cooperativa digitando pelo associado) — fricção é inimiga de frequência.
- **Dia sem relato é dado:** célula sem observação publica suspensão e última data válida, como já desenhado na taxonomia. Silêncio da praça em dia de feira forte é sinal de disponibilidade, não falha a esconder.
- **Calendário da praça:** dias de feira/CEASA, safra/entressafra e feriado local entram no cadastro da praça, para a leitura quantitativa não confundir ausência estrutural com choque.

### 3.4 Incentivos sem prometer token

Informante não reporta por amor ao índice. **[Proposta]** de incentivos reais, em ordem de força:

1. **Acesso ao próprio preço:** quem reporta vê, em troca, o preço dos outros elos e praças, o basis da sua região e o histórico da sua célula — informação que hoje só o atravessador tem. O oráculo devolve inteligência de negociação a quem alimenta a rede.
2. **Crédito e proteção de preço:** histórico de relatos consistentes e de produção vira insumo de análise de crédito e de elegibilidade a contratos de proteção **[Léo, 0.1]**. Reportar bem constrói reputação financeira onde hoje não há bureau.
3. **Reputação pública agregada:** selo de informante consistente por praça/cooperativa (nunca ranking individual punitivo), que vale comercialmente com comprador e indústria.
4. **Remuneração direta por relato válido**, quando houver receita (assinatura de dados, licenciamento do índice): pagamento por observação que passa na validação, com teto por grupo para não virar fazenda de relato. Desenhar a regra já; pagar quando houver caixa e regra publicada.
5. **Nenhuma promessa de token, ponto conversível ou rendimento** nesta fase. Se um dia houver instrumento de incentivo financeiro, ele nasce com regra, lastro e revisão jurídica próprios — promessa vaga hoje vira passivo amanhã.

### 3.5 Anti-manipulação

O desenho parte do princípio de que **alguém vai tentar mover o preço**: atravessador interessado em comprar barato amanhã, produtor querendo valorizar a safra, operador de mesa com posição no derivativo. Defesas em camadas **[Proposta, sobre a base da 0.2]**:

- **Janela fechada com commit-reveal:** dentro da janela diária, o relato entra selado (hash do conteúdo + carimbo); ninguém vê o relato dos outros antes do fechamento. Ao fechar, os relatos são revelados para o cálculo e o hash confere que nada foi alterado depois de ver o conjunto. Isso mata o relato oportunista de última hora copiando ou empurrando a mediana.
- **Hierarquia de evidência** **[Léo, 0.2]**: negócio comprovado (`N`, peso 70% no método principal) > oferta firme (`O`, 20%) > fonte pública e informado (`F`/`D`, restante). Relato sem prova nunca domina referência com prova.
- **Mediana por grupo independente**, mínimos por classe e célula, extremos retidos para revisão documental sem substituição pela mediana **[Léo, 0.2]**.
- **Reputação que cai com desvio:** informante cujo relato fica sistematicamente longe do preço validado da célula — sem explicação de qualidade/prazo/condição — perde nível, peso e, no limite, o credenciamento. Desvio ocasional em mercado volátil não pune; viés persistente, sim. A regra de reputação é pública e o informante vê a própria nota e pode contestar com prova.
- **Prova de negócio quando houver:** nota, contrato, recibo ou registro da cooperativa transformam relato em `N`. A prova fica restrita; publica-se só a contagem e o agregado.
- **Limites por informante, grupo e região:** teto de influência de um grupo na célula, teto de concentração regional na cesta (25% **[Léo, 0.1]**) e diagnóstico retirando um grupo por vez — se tirar um grupo move o preço além do limite definido, a célula entra em revisão antes de publicar **[Léo, 0.2]**.
- **Separação de quem opera:** informante com posição relevante em derivativo sobre a célula declara conflito; operador da mesa e bots da casa **não são informantes** do índice que liquida seus contratos.
- **Trilha completa:** relato original, hash, validação, decisão e correção versionados. Correção nunca edita o passado em silêncio; publica versão nova ligada à anterior **[Léo, 0.2]**.

---

## 4. Heterogeneidade: custo não é preço, dispersão não é ruído

### 4.1 O problema como o Léo colocou

**[Léo]** “O preço do produtor nem sempre é realidade, porque para um o fertilizante pesou, para outro a safra quebrou, para outro o pesticida não rolou. A variação, a disponibilidade e uma série de questões para cada região influenciam muito.”

**[Proposta]** Três coisas diferentes costumam ser confundidas num relato de “preço”, e o modelo as separa em campos distintos:

1. **Preço de mercado:** por quanto a mercadoria de uma especificação trocou de mãos (ou foi ofertada firmemente) naquela praça, elo e dia. É o que entra no índice.
2. **Custo de produção:** quanto custou produzir aquela unidade para aquele produtor — fertilizante, defensivo, mão de obra, perda de safra. Custo explica margem e risco de oferta futura; **não é preço** e não entra na mediana. Produtor com custo alto não “merece” preço maior no índice; merece ser enxergado no indicador de margem.
3. **Disponibilidade:** quanto há para vender, por quanto tempo, com que qualidade. Em perecível, disponibilidade é metade do preço: quem tem produto maduro hoje aceita o que houver; quem pode esperar, não.

### 4.2 Como o modelo separa

- **Relato com três blocos:** preço praticado/ofertado; quantidade disponível e janela de venda; e, opcional e agregado, faixa de custo e ocorrência de choque (quebra, praga, chuva) em vocabulário controlado. Custo individual nunca é publicado; vira indicador agregado de margem por praça/categoria quando houver amostra.
- **Decomposição estatística:** o preço da célula é lido como fator comum da praça/elo + efeito de qualidade + efeito de prazo/condição + resíduo do informante. Resíduo persistente de um grupo vira conversa de reputação ou de especificação mal cadastrada; resíduo de todos ao mesmo tempo é choque de mercado. **[Proposta]** Modelo de efeitos aleatórios por grupo/praça, estimado sobre a série de observação, é a tradução quantitativa honesta da heterogeneidade — em vez de fingir que todo produtor é o produtor médio.
- **Seleção de quem reporta:** quem quebrou a safra não tem preço para reportar; quem colheu bem, tem. Se só reporta quem vendeu, a série sofre viés de sobrevivência. Correção parcial: relato de **disponibilidade zero/quebra** também é relato válido e entra no indicador de oferta; cooperativa reporta o agregado dos associados, incluindo quem não colheu.
- **Censura por estoque:** preço observado só existe onde houve mercadoria. Célula suspensa por falta de amostra em plena safra é anomalia a investigar; em entressafra, é o esperado — e a página diz qual dos dois é.

### 4.3 Dispersão como volatilidade realizada do físico

Para cada célula e dia, publicar junto do preço **[Proposta]**:

- **Dispersão entre grupos:** intervalo interquartil e desvio absoluto mediano dos relatos válidos, em % do preço.
- **Amplitude entre elos e praças:** basis do dia e sua variação.
- **Taxa de suspensão e cobertura:** quantas células publicaram, quantas suspenderam, quantos grupos por trás de cada número.

Dispersão alta com amostra boa é **volatilidade realizada do mercado físico** — insumo direto para margem de garantia, precificação de opção e leitura de estresse. Dispersão alta com amostra magra é incerteza de medição. Publicar os dois separados (dispersão e tamanho de amostra) é o que permite ao mercado quantitativo precificar risco sem ser enganado por ruído de coleta.

---

## 5. Perecibilidade e clima: o subjacente que derrete

### 5.1 Decaimento temporal

**[Léo]** Produtos altamente perecíveis, em que sol, gradação, chuva ou vento influenciam a cadeia inteira durante uma safra.

**[Proposta]** Perecível não é ativo que espera: ele tem **meia-vida comercial**. O modelo trata isso explicitamente:

- **Janela de colheita e vida de prateleira por especificação:** cadastro da especificação ganha campos de janela típica de colheita por região, vida útil pós-colheita e curva de perda de qualidade/quantidade ao longo dos dias. Preço de produto colhido há cinco dias não é o mesmo bem que o colhido hoje — ou a especificação separa, ou o relato carrega a idade.
- **Conveniência negativa:** em finanças, carregar estoque tem custo e benefício de conveniência. No perecível em pico de safra, o benefício inverte: segurar é perder. Isso explica preço abaixo do custo em semana de colheita forte e deve aparecer na curva de prazo (seção 2.2) como inclinação forte e sazonal, não como “erro” do índice.
- **Quantidade aproveitável:** normalização por kg aproveitável, não só kg bruto, quando a perda for mensurável — a mesma lógica da Matriz de Equivalência dos textos **[Léo, 0.2]**.
- **Exemplo ilustrativo:** se uma especificação perde qualidade de forma relevante em poucos dias, um contrato com entrega física em 30 dias não é o mesmo instrumento que liquidação financeira contra o índice do mês. Por isso o desenho de derivativo da seção 6 é de liquidação financeira: o perecível não viaja até o vencimento; o preço, sim.

### 5.2 Clima como covariável e como subjacente

- **Covariáveis por praça e dia:** chuva acumulada, temperatura, graus-dia de crescimento, vento, geada, radiação quando disponível — de fonte pública meteorológica, ligadas à praça e à janela fenológica da cultura. Entram como **explicação e alerta**, nunca como ajuste silencioso do preço: o índice mede preço; o clima ajuda a entender e antecipar.
- **Choque climático como evento da série:** quebra por chuva na colheita, vento derrubando fruto, sol excessivo queimando qualidade — registrados como evento datado por praça/categoria, para a série histórica não tratar salto de preço como mistério.
- **Derivativo climático acoplado:** sobre a mesma rede, contrato de clima (chuva acumulada na janela, graus-dia, dias de geada) liquida contra estação/série pública, e o **par** preço + clima permite hedge composto: o produtor se protege da queda de preço e da quebra de quantidade, que são riscos correlacionados e opostos conforme o elo. Desenho conceitual nesta fase; qualquer oferta real exige revisão regulatória própria.
- **Gradação sob clima:** sol e chuva mudam classe e calibre da safra inteira. A distribuição de qualidade reportada (quanto da colheita saiu classe A/B/refugo) é indicador publicado por célula — é o canal pelo qual clima vira basis de qualidade antes de virar preço médio.

---

## 6. Desenho quantitativo: derivativos sobre o índice

Tudo nesta seção é **[Proposta]** de desenho, sobre a base **[Léo]**: mesa com bots, AMM, clearing automatizado e RLP, orquestrando diariamente o preço da realidade do agricultor para um mercado “sedento por alfas, gamas e resultados”. Nada aqui é oferta de contrato; operação real exige caminho regulatório próprio (seção 8).

### 6.1 Liquidação: diária para marcar, mensal para liquidar

- **Marcação diária** pela série de observação da célula (com amostra e dispersão exibidas): é o preço de tela, de margem e de simulação.
- **Liquidação final** contra o **índice mensal oficial** da célula/elo correspondente, calculado com os mínimos plenos e a metodologia versionada **[Léo, 0.2]** — ou, para contrato desenhado sobre observação, contra a **média de um período de apuração** declarado (ex.: média das observações válidas de N dias de publicação), nunca contra um único dia magro. Média de período é a defesa clássica contra manipulação de um dia só e contra célula suspensa no vencimento.
- **Fallback em cascata, publicado antes:** se a célula liquidante suspender, a regra desce degraus pré-definidos — janela de apuração estendida, praça substituta da Matriz de Equivalência com diferencial publicado, elo adjacente com spread histórico declarado — e só em último caso liquidação por comitê com ata pública. Fallback inventado no vencimento destrói o contrato; fallback escrito no nascimento é parte do preço.
- **Liquidação financeira** como padrão: perecível não se entrega contra contrato padronizado sem virar problema de qualidade, frete e perda. Entrega física, se um dia existir, é contrato separado com especificação e praça de entrega próprias.

### 6.2 Família de contratos

1. **Futuro/termo por elo:** sobre E1 (produtor), E3 (atacado) ou E4 (indústria) de uma célula ou cesta de praças. É o hedge direto de cada posição.
2. **Contrato de spread/basis:** liquida na diferença entre elos ou praças (E3−E1, praça A−praça B, classe A−classe B). É o instrumento heterodoxo central: negocia-se a margem da cadeia, não só o nível do preço. Atravessador, cooperativa e indústria vivem de spread; é natural que o derivativo deles seja de spread.
3. **Perpétuo sobre a observação diária**, com funding ancorado na diferença entre o preço do perpétuo e a série de observação — só faz sentido com observação diária robusta e amostra mínima diária definida; antes disso, é simulação. Funding não corrige oráculo fraco; só expõe a fraqueza mais rápido.
4. **Opções sobre índice mensal e sobre spread:** proteção assimétrica para produtor (piso) e indústria (teto), precificadas com a volatilidade realizada do físico (seção 4.3).
5. **Climático acoplado** (seção 5.2), vendido sozinho ou em pacote com o contrato de preço.

### 6.3 Rolagem, curva e sazonalidade

- **Curva a termo por safra:** vencimentos alinhados ao calendário agrícola da cultura/região, não ao calendário financeiro genérico. Mês de colheita e mês de entressafra são regimes diferentes; a curva publica essa diferença em vez de alisá-la.
- **Rolagem declarada:** índice contínuo para análise usa regra pública de rolagem entre vencimentos, com o custo de rolagem exibido — em perecível sazonal, rolar pode custar caro e isso é informação, não defeito.
- **Sazonalidade como fator, não como surpresa:** série histórica de observação alimenta componente sazonal por célula; desvio do padrão sazonal é o sinal que o quant negocia.

### 6.4 Superfície de volatilidade do físico

**[Proposta]** A volatilidade deste mercado tem três eixos, e publicá-los é o produto quantitativo:

- **Por tenor:** observação diária oscila mais que índice mensal; opção curta e longa não têm a mesma vol.
- **Por elo:** E1 (porteira) tende a ser mais volátil e disperso que E3, e E5 (varejo) mais rígido — a vol “anda” pela cadeia com atraso e amortecimento. Medir esse amortecimento é medir poder de mercado.
- **Por praça e regime:** safra × entressafra, praça com muitos informantes × praça magra, ano de clima normal × ano de choque.

Superfície estimada da dispersão entre grupos + variação temporal da série, sempre com tamanho de amostra ao lado. Vol sem amostra é número de marketing; vol com amostra é insumo de margem e de opção.

### 6.5 Gregas traduzidas para este mercado

O Léo citou alfa e gama como a linguagem do mercado que ele quer atrair **[Léo]**. Tradução honesta **[Proposta]**:

- **Delta:** sensibilidade do contrato ao preço da célula/elo de referência. Hedge de produtor é delta de E1, não de E3 — usar o elo errado deixa basis aberto.
- **Gama:** quanto o delta muda quando o preço anda — em perecível com oferta que some (quebra, fim de janela), gama explode perto de escassez: o preço não anda em linha reta, ele salta quando a prateleira esvazia. Quem vende opção aqui precisa de margem para salto, não para passeio.
- **Vega:** sensibilidade à volatilidade do físico — sobe em janela climática crítica e cai depois da colheita confirmada.
- **Theta:** decaimento temporal tem dois relógios — o da opção e o do produto apodrecendo. Contrato sobre perecível carrega theta físico que nenhum modelo de bolsa de grão armazenável captura.
- **Rho e câmbio:** juro do crédito rural e, para produto exportável (cacau, manga, abacate), câmbio entram como fatores declarados.
- **Alfa:** neste desenho, alfa não é promessa de retorno; é a vantagem informacional legítima de quem lê basis, dispersão, clima e calendário de safra melhor que a média — sobre dado público e simétrico. Se o alfa depender de dado que só a casa vê, o desenho falhou.

### 6.6 Limites, margem e circuit breaker

- **Margem pela dispersão:** garantia calculada sobre volatilidade realizada da célula e largura do basis, com adicional para célula magra ou em regime de choque climático. Célula sem amostra não abre contrato novo.
- **Limites de posição** por participante, por célula e por elo, com concentração máxima em relação ao volume físico reportado — derivativo muito maior que o físico que o liquida é convite à manipulação do oráculo.
- **Circuit breaker de referência:** se a observação diária saltar além de faixa pré-definida sem confirmação de amostra/clima/evento, a marcação entra em revisão, a negociação do contrato pausa e a célula publica o motivo. Pausar com explicação protege o índice; deixar passar preço podre contamina a série.
- **Bots da casa identificados** e separados do oráculo **[Léo, escopo ARM]**: market making próprio provê liquidez, mas volume da casa é publicado separado do volume de terceiros, e bot não reporta preço ao índice.

---

## 7. Governança e independência

**[Léo, 0.1/0.2]** Comitê de metodologia independente, regras públicas, separação de funções — quem calcula não negocia —, auditoria, penalidade para dado falso e princípios de governança de índices como guia, sem alegar certificação que não existe.

**[Proposta]** de arranjo mínimo crível desde o dia um:

| Função | Quem | O que não pode fazer |
|---|---|---|
| Coleta e credenciamento | Equipe do oráculo + cooperativas parceiras | Alterar relato recebido; ver relato selado antes do fechamento |
| Validação | Validador independente da coleta | Validar relato do próprio grupo econômico |
| Cálculo | Equipe de cálculo, código versionado e reproduzível | Mudar parâmetro fora de revisão publicada |
| Segundo revisor | Pessoa/equipe distinta, reproduz o fechamento | Assinar sem reproduzir |
| Comitê de metodologia | Membros com conflito declarado em ata | Decidir caso concreto de célula em que tenha posição |
| Mesa/marketplace (ARM/Store) | Operação separada, pessoas e sistemas | Reportar preço ao índice; acessar relato selado; pedir ajuste de referência |
| Auditoria | Revisão periódica externa quando houver escala/receita | — |

- **Publicação com trilha:** cada fechamento diário e mensal publica preço, amostra, classes de evidência, dispersão, suspensões, versão da metodologia e hash do conjunto de relatos agregados. Correção gera versão nova com motivo; a anterior continua acessível.
- **Mudança de metodologia** só por revisão anunciada, com período de consulta e vigência futura — nunca retroativa para favorecer posição aberta.
- **Conflito declarado:** informante, membro de comitê e operador com posição em contrato sobre célula que influenciam declaram; a declaração é registrada e, para comitê, pública em resumo.

---

## 8. Caminho objetivo em degraus: mercado quantitativo e capa de notícia

**[Proposta]** — sofisticação no desenho, objetividade na ordem. Cada degrau tem critério verificável de saída; nenhum degrau promete o seguinte.

### Degrau 0 — Publicar a observação com rótulo honesto (já)

- Páginas por produto/praça/elo com o que houver: snapshot atual rotulado como referência de terceiros defasada, células suspensas explicadas, cadastro dos 92 produtos e da taxonomia no ar.
- Boletim diário curto e público: o que subiu, o que caiu, onde o spread abriu, onde faltou dado. É a semente da “capa de notícia”: número novo todo dia, com método aberto, sobre o preço da comida — assunto que interessa a todo mundo.
- **Não prometer:** índice oficial, preço “em tempo real”, cobertura nacional, retorno de investimento.

### Degrau 1 — Rede nas praças onde há relação

- Credenciar cooperativas e informantes nas praças de relação própria do Léo, começando pelo relato diário estruturado e pela janela fechada com commit-reveal.
- Publicar cobertura real: quantos grupos, quantas células publicando, quantas suspensas. A métrica de vaidade é proibida; a métrica é amostra.
- **Marco verificável:** primeira célula com mínimos do método inicial atingidos por relatos da rede, reproduzida por segundo revisor.

### Degrau 2 — Séries por elo e spreads publicados

- E1 e E3 publicando na mesma praça/produto; primeiro basis produtor→atacado com decomposição frete/perda/margem.
- Dispersão e volatilidade realizada do físico como série pública.
- **Marco verificável:** primeiro mês de basis diário sem buraco fabricado — suspensão declarada conta como funcionamento, não como falha.

### Degrau 3 — Índice mensal oficial e simulação quantitativa

- Fechamento mensal da cesta com mínimos plenos, pesos e limites dos textos **[Léo, 0.2]**, boletim com contribuições e cobertura.
- No ARM, simulação de futuro/spread/perpétuo contra a série real de observação, bots identificados, margem pela dispersão — dinheiro de mentira, regra de verdade.
- **Marco verificável:** três fechamentos mensais consecutivos reproduzidos, sem correção silenciosa.

### Degrau 4 — Mercado quantitativo de verdade

- API pública versionada, histórico limpo, superfície de volatilidade, calendário de safra/clima — o pacote que fundo quant consome.
- Contratos reais só com desenho regulatório aprovado para a estrutura escolhida, clearing e garantias de verdade, e limites ligados ao volume físico.
- **Marco verificável:** primeiro contrato liquidado contra índice mensal publicado, com fallback nunca acionado por improviso.

### A “capa de notícia” sem virar hype

O que gera capa não é adjetivo; é **fato novo e verificável sobre o preço da comida**, publicado antes de todo mundo porque a rede viu primeiro: quebra de safra aparecendo na dispersão antes do varejo, spread de agregação dobrando numa praça, açaí ganhando primeira referência pública diária da história. Cada boletim cita método, amostra e limitação. Jornalista e fundo perdoam índice experimental; não perdoam número inventado. A visibilidade que o Léo quer **[Léo]** se constrói com a mesma disciplina que protege o índice: publicar todo dia, suspender quando faltar dado, corrigir em público.

---

## 9. Riscos honestos

1. **Manipulação por atravessador ou por qualquer elo concentrado.** Quem agrega volume numa praça pode tentar reportar compra barata para ancorar negociação do dia seguinte. Defesas: janela selada, mediana por grupo, prova de negócio, reputação, limite de influência e diagnóstico de retirada de grupo. Risco residual existe e é declarado: praça com um grupo dominante não publica referência oficial, publica observação com o aviso.
2. **Informante sem incentivo não reporta.** Relato diário é trabalho. Sem devolução de inteligência, crédito/proteção e, quando houver caixa, remuneração por relato válido, a rede nasce empolgada e morre em semanas. O desenho de incentivo (seção 3.4) não é acessório; é metade do produto.
3. **Dado esparso onde a tese mais precisa.** O snapshot atual tem Norte com fração mínima das linhas e açaí sem preço. A região do produto-foco é a menos coberta por fonte pública — a rede precisa nascer lá por relação e cooperativa, não por raspagem de boletim.
4. **Viés de seleção e de sobrevivência.** Quem colheu reporta; quem quebrou, some. Sem relato de disponibilidade zero e agregado de cooperativa, o índice mede o preço de quem sobreviveu e subestima o choque.
5. **Privacidade do agricultor.** Preço recebido, quantidade e quebra de safra são dado sensível de negócio e de vida. Pseudonimização, agregação com amostra mínima para publicar, sigilo da prova e consentimento claro são requisitos, não gentileza. Vazamento aqui destrói a rede e expõe a companhia.
6. **Regulação de derivativos e de índice de referência.** Futuro, perpétuo, opção, clearing e intermediação têm dono regulatório no Brasil; índice usado para liquidar contrato atrai exigência de governança. Simulação, metodologia e publicação de observação avançam já; oferta real de contrato só com estrutura jurídica desenhada para isso. Este documento não é parecer jurídico.
7. **Conflito estrutural do grupo.** O mesmo ecossistema quer calcular o índice, operar marketplace, mesa com bots e clearing. Sem separação de pessoas, sistemas e acesso a relato selado — declarada publicamente — nenhum fundo diligente leva a referência a sério, por melhor que seja a matemática.
8. **Clima e perecibilidade quebram modelo estacionário.** Série curta, regime de safra e choque climático fazem volatilidade histórica subestimar o salto. Margem e limite precisam de adicional de regime, e contrato novo em célula sem histórico de safra completa nasce pequeno ou não nasce.
9. **Promessa maior que o dado.** O risco de comunicação é o mais rápido de materializar: chamar observação de índice oficial, snapshot de terceiro de preço AKIN, simulação de mesa operando. Cada rótulo honesto deste desenho existe para impedir exatamente isso.

---

## 10. Perguntas para o Léo decidir (máx. 6)

1. **Elo âncora:** o índice mensal oficial continua sendo o atacado (E3), como nos textos, com E1 produtor como série irmã — ou o Léo quer o preço na porteira (E1) como a referência principal da casa, por ser a “realidade do agricultor”?
2. **Porta de entrada da rede:** começamos credenciando via cooperativas de relação própria (quais praças?) ou via convite aberto a agricultor cadastrado, com verificação posterior?
3. **Incentivo inicial:** antes de haver receita para remunerar relato, a devolução é inteligência de preço + reputação para crédito/proteção — isso basta para as cooperativas que o Léo conhece, ou ele já quer desenhar remuneração por relato válido desde o degrau 1?
4. **Commit-reveal desde o dia um:** janela diária selada mesmo com poucos informantes (mais confiança, mais fricção) ou janela simples no começo e selo quando a mesa/simulação começar a consumir a série?
5. **Contrato-símbolo da simulação:** o primeiro instrumento simulado no ARM é futuro por elo, contrato de spread produtor→atacado ou perpétuo sobre a observação — e sobre qual produto, sabendo que açaí é o foco mas hoje não tem preço nenhum?
6. **Separação declarada:** qual separação entre oráculo, marketplace e mesa o Léo assume publicamente desde já — pessoas distintas, comitê com membro externo, auditoria periódica — para sustentar a tese perante fundo e imprensa?

---

## 11. Resumo em uma frase

**[Léo]** Oráculo descentralizado, agricultor e cooperativa reportando todo dia, camadas da cadeia separadas, modelo heterodoxo de derivativos sobre índice para produto perecível, rumo ao mercado quantitativo e à capa de notícia. **[Proposta]** Publicar a estrutura inteira — preço por elo, spread, dispersão, clima e suspensão honesta — com coleta selada, evidência hierarquizada e governança separada da mesa; derivativo liquida contra média de período e índice mensal, nunca contra um dia magro. Ambição de cobertura, freio de evidência, sofisticação onde ela paga: no basis.
