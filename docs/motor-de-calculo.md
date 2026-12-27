# Índice AKIN — Motor de cálculo

Documento de desenho preparado em 27/12/2026 para discussão e implementação no repositório `-ndice-Akin-`, a pedido do Léo: “Desenha o motor de cálculo do Índice”, publicado com aprovação do Léo.

**Como ler as marcações**

- **[Léo]/[Textos]** = decisão do Léo ou regra dos textos dele (Documento 0.1, Nota Técnica 0.2, taxonomia e modelo heterodoxo já registrados neste repositório).
- **[Proposta]** = desenho desta proposta onde os textos não fecham, para aprovar, riscar ou ajustar.
- Número em exemplo é **ilustrativo** quando dito; nenhum número novo aqui é fato medido.

---

## 1. O que o motor é — e o que ele se recusa a fazer

O motor transforma observações de preço físico — negócio comprovado, oferta firme, fonte pública e preço informado — em três saídas auditáveis:

1. **Preço de referência da célula**: produto-especificação × praça × elo da cadeia × prazo, com amostra, evidência e dispersão declaradas.
2. **Série diária de observação** (não-oficial) e **índice mensal oficial em pontos** (base 1.000), um só dado, dois rótulos honestos.
3. **Spreads e indicadores**: basis entre elos e praças, dispersão como volatilidade realizada do físico, cobertura e suspensão como sinais publicados, não escondidos.

Recusas que são regra, não defeito **[Léo/Textos]**:

- Sem amostra mínima, **suspende e mostra que suspendeu** — não repete preço, não trata ausência como variação zero, não reparte peso de classe de evidência ausente no cálculo oficial.
- Não mistura elo, variedade, qualidade nem prazo na mesma célula para “encher” amostra.
- Não converte unidade sem peso/fator documentado; faixa de peso não converte.
- Custo de produção não é preço e não entra na mediana; clima explica, nunca ajusta o preço em silêncio.
- Quem calcula não reporta preço nem opera a mesa que liquida contra o índice.

## 2. Pipeline em etapas

```text
[1 Ingestão] → [2 Validação] → [3 Normalização] → [4 Agrupamento]
      │              │                │                    │
      │              │                │                    ▼
      │              │                │          [5 Preço da célula]
      │              │                │                    │
      ▼              ▼                ▼                    ▼
 bruto imutável  rejeição/       preço canônico   [6 Agregações]
 + hash          retenção        + prova          praça/UF/região/
                                                  categoria/Brasil
                                                       │
                              [9 Publicação/API] ◄── [7 Cesta e pontos]
                              [10 Auditoria]     ◄── [8 Spreads/dispersão]
```

| Etapa | Entrada | Saída | Regra central |
|---|---|---|---|
| 1. Ingestão | relato da rede, boletim público, arquivo de parceiro | observação bruta imutável + hash + carimbo | nada entra sem fonte, permissão de uso e data do evento **[Textos]** |
| 2. Validação | observação bruta | válida / retida / rejeitada / duplicada, com motivo | rejeição é dado: fica registrada e contável |
| 3. Normalização | valor, quantidade, unidade original | preço canônico (R$/kg, R$/litro, R$/dúzia etc.) + fator + prova | conversão só com peso/fator documentado **[Léo, 0.2]** |
| 4. Agrupamento | observações válidas da célula/período | um voto por grupo independente e classe | grupo vota pela evidência mais forte **[Léo, 0.2]** |
| 5. Preço da célula | votos por classe N/O/F/D | mediana por classe + combinação ponderada, ou suspensão | 70/20/5/5 no principal; 50/30/20 no inicial **[Textos]** |
| 6. Agregações | preços de célula válidos | produto, categoria, UF, macrorregião, Brasil | relativo ponderado, nunca média simples de preços brutos **[Proposta]** |
| 7. Cesta e pontos | células da cesta com par válido | variação mensal e nível em pontos, base 1.000 | pares para 100% do peso ou suspende o oficial **[Textos]** |
| 8. Spreads/dispersão | células válidas comparáveis | basis por elo/praça/qualidade/prazo; IQR, MAD, cobertura | spread sem os dois lados válidos não publica **[Proposta]** |
| 9. Publicação | resultados versionados | página, boletim, API, com amostra e selos | público é agregado; prova comercial nunca é pública **[Textos]** |
| 10. Auditoria | tudo acima | hash do cálculo, versão da metodologia, reprodução | segundo revisor reproduz antes de assinar **[Léo, 0.2]** |

O motor é **determinístico**: mesmos dados brutos + mesma versão de parâmetros + mesma versão de código ⇒ mesmo resultado, bit a bit nos valores publicados. Qualquer aleatoriedade (ex.: desempate) é proibida; desempate é por chave ordenada e documentada **[Proposta]**.

## 3. Cadastros que o motor consome

O motor não inventa cadastro; ele lê cadastros versionados e recusa observação que aponte para código inexistente.

- **`produto`** — já existe: `data/produtos.json`, 92 produtos, slug estável, categoria/subcategoria, unidade canônica, `status_cotacao`, `cesta_indice` (15 slugs), `foco` (açaí), `derivado_de`, aliases. O motor trata `produtos.json` como somente leitura e valida contra `data/produtos.schema.json`.
- **`especificacao`** **[Proposta, lacuna conhecida]** — `codigo`, `produto_slug`, variedade, classe, calibre, maturação, umidade, embalagem, peso líquido comprovado quando aplicável, vigência. Hoje variedade vive no slug (banana-prata × banana-nanica) ou em texto livre; o motor aceita o slug atual como especificação implícita na v1, mas o cadastro de especificações é pré-requisito para agregar sem misturar.
- **`praca`** **[Proposta, lacuna conhecida]** — `codigo` (ex.: `ceasa-sp`, `belem-pa`), nome, município, UF, macrorregião, tipo (`ceasa/polo/cooperativa/industria/porto/atacado`), coordenadas, fuso, calendário local (dias de feira/CEASA, feriados). Sem praça cadastrada, não há célula — e sem célula, o mapa mostra o buraco em vez de fingir cobertura.
- **`grupo_independente`** (restrito) — id pseudonimizado, tipo de agente, elos que pode reportar, vínculos declarados, verificação. Público só como contagem.
- **`fonte`** — código, nome, tipo (`publica/rede/parceiro`), permissão de uso, edição/versão, limitações conhecidas. Fonte sem permissão registrada não alimenta cálculo publicável **[Textos]**.
- **`unidade`** — registro de unidades e grafias (seção 5), com fator para a canônica e prova exigida.
- **`parametros`** — arquivo versionado com todos os limiares do motor (mínimos, pesos, extremos, janelas, tetos). Parâmetro fora do código: mudar parâmetro é revisão de metodologia, com vigência futura, nunca edição silenciosa **[Proposta]**.

## 4. Modelo de entrada: a observação de preço

Um registro por evidência recebida, **imutável**; correção gera versão nova ligada à anterior **[Léo, 0.2]**.

| Bloco | Campos |
|---|---|
| Identidade | `id` (UUID), `versao_de` (id anterior ou nulo), `produto_slug`, `especificacao_codigo`, `praca_destino_codigo`, `elo` (`E1` produtor, `E2` agregação, `E3` atacado/CEASA, `E4` indústria, `E5` varejo), `prazo_entrega_faixa` (`0_7d` principal; `30d`, `60d`, `90d` séries separadas), `classe_evidencia` (`N/O/F/D`) |
| Quem | `grupo_id` pseudonimizado (rede) ou `fonte_codigo` (pública); `tipo_agente` (produtor, cooperativa, atravessador, atacadista, indústria, varejo, fonte pública) |
| Proveniência | `canal` (app, mensagem estruturada, cooperativa, boletim, arquivo), `documento_hash`, `permissao_uso`, `recebido_em` (UTC), `janela_coleta` |
| Mercadoria | quantidade, `unidade_original` (grafia como veio), `unidade_codigo` (normalizada), peso líquido comprovado, qualidade/classe, idade pós-colheita em dias quando aplicável |
| Mercado | `praca_origem_codigo` (quando houver), destino, condição de pagamento (à vista/a prazo e dias), frete incluso ou não, tributos inclusos, descontos |
| Valor | `valor_total`, moeda (BRL na v1), volume negociado/ofertado quando houver |
| Tempo | `data_evento` (data do negócio/oferta/boletim, não do envio), fuso da praça |
| Blocos separados | disponibilidade (quantidade, janela de venda, zero/quebra), faixa de custo e choque em vocabulário controlado — **não entram no preço** |
| Validação | `estado`, `motivo`, validador, `decidido_em`, `preco_canonico`, `fator_conversao`, `prova_conversao` |

### 4.1 A célula

**Célula = especificação × praça de destino × elo × faixa de prazo** **[Proposta sobre base dos Textos]**, com condição padrão da série principal: venda, à vista, entregue na praça, entrega em 0–7 dias **[Léo, 0.2]**. Pagamento a prazo, retirada na origem e prazo de 30/60/90 dias são séries irmãs com chave própria — nunca misturadas à principal. Origem é atributo da observação (alimenta o basis de origem), não parte da chave, exceto no E1, em que a praça da célula é a praça de origem/coleta do produtor.

Estados da célula por período: `publicando_oficial`, `observacao`, `indicacao_fraca`, `suspensa_sem_amostra`, `suspensa_sem_fonte`, `suspensa_em_revisao`, `em_cadastro`. A célula existe no mapa desde o cadastro, mesmo suspensa **[Léo: “todos”]**.

### 4.2 Regras de rejeição (etapa 2)

Rejeita-se — registrando motivo, sem apagar o bruto — observação com:

- produto/especificação/praça/elo fora do cadastro, ou especificação incompatível com o produto;
- sem fonte verificável, sem permissão de uso, ou grupo não credenciado para aquela classe (ex.: grupo novo reportando `N` sem prova de negócio);
- oferta de **compra** ou previsão de safra tentando entrar como preço **[Léo, 0.2]** (vão para sinais separados, fora do cálculo);
- valor ≤ 0, quantidade ≤ 0, data do evento futura além da tolerância de fuso, ou fora da janela de aceitação do período;
- duplicata exata (mesmo documento/hash) ou republicação de fonte pública já contada na classe `F`;
- unidade sem conversão documentada para a canônica do produto (fica retida como “não normalizável”, visível na contagem, fora da mediana);
- partes relacionadas tentando votar como grupos distintos (colapsam num grupo só; se a relação foi omitida, é caso de governança, não só de cálculo).

Retenção ≠ rejeição: extremo estatístico e divergência de fonte ficam **retidos para revisão documental**, fora do cálculo até decisão registrada, sem substituição pela mediana **[Léo, 0.2]**.

## 5. Normalização: unidade, qualidade e as 287 grafias

O snapshot atual da Store/Broker tem **287 grafias de unidade** e 532 pares produto+rótulo, sem preço canônico — é o tamanho real do problema que esta etapa resolve **[fato do reaproveitamento]**.

Regras **[Léo, 0.2 + Proposta]**:

1. **Preço canônico** = (valor entregue, com tributos, líquido de descontos; frete somado só se estiver fora do preço e for verificável) ÷ quantidade líquida na unidade canônica do produto (`kg` para 79 dos 92; `litro`, `dúzia`, `cabeça`, `arroba (15 kg)`, `tonelada`, `unidade` nos demais, conforme `produtos.json`).
2. **Registro de unidades**: cada grafia conhecida (“CX 20KG”, “caixa”, “BDJ”, “CENTO”…) mapeia para um `unidade_codigo` com: dimensão (massa/volume/contagem), fator para a canônica **quando o fator é da unidade** (ex.: tonelada→kg), ou exigência de **peso líquido comprovado por observação** quando o fator é da embalagem (caixa de banana só converte com peso comprovado). Grafia nova entra em quarentena: não normaliza até alguém cadastrar com prova.
3. **Faixa de peso não converte** (“caixa de 18 a 22 kg” sem peso do lote = não normalizável). Anomalia de rótulo (“VERDE”, “Preço” como unidade) idem.
4. **Qualidade não se converte**: classe A e classe B são células/especificações distintas; o motor nunca aplica desconto de qualidade inventado para juntar amostras. O basis de qualidade (A − B) é saída publicada, não ajuste de entrada.
5. **Kg aproveitável** (perda mensurável, lógica da Matriz de Equivalência) é indicador derivado publicado ao lado, nunca substitui o preço canônico da referência na v1.
6. **Arredondamento**: cálculo interno em decimal de alta precisão; preço publicado com 4 casas significativas no mínimo e exibição amigável por unidade; índice em pontos com duas casas **[Textos]**. Arredondar é só na borda de publicação.

## 6. Cálculo da célula: a decisão matemática central

### 6.1 Um grupo, um voto, pela evidência mais forte

Dentro de célula × período, cada grupo independente é reservado à sua classe mais forte (**N > O > D**; `F` é voto da fonte originadora, republicador não vota) **[Léo, 0.2]**. O voto do grupo na classe é a **mediana das suas observações válidas** naquele período. Operação contada uma vez: mesmo negócio reportado pelos dois lados entra uma vez, na classe `N`, com as duas proveniências ligadas.

### 6.2 Combinação entre classes: medianas por estrato, pesos fixos

Cada classe entra pela **mediana dos votos dos seus grupos** e as classes combinam com pesos fixos **[Textos]**:

- **Método principal:** `P = 0,70·med(N) + 0,20·med(O) + 0,05·med(F) + 0,05·med(D)`
- **Método inicial:** `P = 0,50·med(O) + 0,30·med(F) + 0,20·med(D)`

**Por que não uma mediana ponderada única sobre todos os votos [Proposta, justificativa]:** numa mediana ponderada agrupada, bastaria encher a célula de relatos `D` para deslocar o preço, e o peso de 70% do negócio comprovado viraria refém da contagem de informantes. Combinar medianas por estrato com peso fixo preserva exatamente a hierarquia de evidência que os textos mandam: negócio comprovado manda 70% tenha 5 ou 500 grupos, e cada estrato continua robusto por dentro (mediana). O custo conhecido é perder eficiência estatística quando um estrato é muito maior que outro — custo aceito em troca de auditabilidade: qualquer pessoa refaz a conta com quatro medianas e quatro pesos.

A divisão do bloco de 10% em 5% F + 5% D é **proposta de teste da Nota Técnica 0.2**, não definição fechada — por isso vive em `parametros`, versionada, e a calibração dela é etapa formal antes da divulgação oficial **[Textos]**.

**Exemplo ilustrativo** (números inventados só para a conta): célula tomate × CEASA-SP × E3, mês com med(N)=R$ 4,20/kg, med(O)=R$ 4,50, med(F)=R$ 4,00, med(D)=R$ 4,60. Principal: `0,70·4,20 + 0,20·4,50 + 0,05·4,00 + 0,05·4,60 = 2,94 + 0,90 + 0,20 + 0,23 = R$ 4,27/kg`. Repare que o informado alto (4,60) mexe só 5% — é a hierarquia funcionando.

### 6.3 Mínimos, transição e suspensão (oficial mensal)

Mínimos de **grupos independentes por célula/mês** **[Léo, 0.2]**:

| Método | N | O | F | D | Total |
|---|---:|---:|---:|---:|---:|
| Principal | ≥5 | ≥3 | ≥2 | ≥3 | 13 |
| Inicial | — | ≥3 | ≥2 | ≥3 | 8 |

- **Transição [Textos]:** principal só após 3 meses consecutivos com todos os mínimos; senão, inicial exigindo mínimos no mês atual e no anterior. Variação sempre com o mesmo método nas duas pontas; troca de método recalcula o denominador comparável, sem mudar o nível publicado.
- **Rebaixamento [Proposta, textos não fecham]:** célula no principal que falhar nos mínimos por 2 meses seguidos volta ao inicial no mês seguinte, com aviso publicado; falhando também no inicial, suspende. Histerese de 2 meses evita a célula piscar de método a cada mês magro.
- **Suspensão [Textos]:** sem mínimos ou sem par válido, a célula suspende naquele mês. É vedado repartir peso de classe ausente, repetir preço anterior ou tratar ausência como variação zero.
- **Republicação:** correção de observação ou de fonte gera versão nova do preço da célula ligada à anterior, com motivo; o valor antigo continua consultável. Divergência de fonte preserva versões e aguarda confirmação da edição válida — não se tira média de divergência **[Textos]**.

### 6.4 Extremos e diagnóstico de influência

Sobre os votos de grupo **dentro de cada classe** da célula/período **[Proposta de operacionalização]**:

- Com ≥5 grupos e MAD > 0: sinaliza voto fora de `mediana ± 3 × 1,4826 × MAD`.
- Nos demais casos: sinaliza desvio > 20% da mediana da classe.
- Sinalizado fica **retido fora do cálculo** até revisão documental com decisão e prazo registrados; confirmado como erro/manipulação, exclui-se com motivo; confirmado como mercado (choque real), reentra e o episódio fica na trilha. Se a retenção derrubar a célula abaixo do mínimo, a célula suspende ou rebaixa de rótulo — não se “completa” a amostra com o extremo.
- **Leave-one-group-out [Textos]:** recalcular a célula retirando um grupo por vez; se algum grupo sozinho mover o preço > 5%, a célula entra em revisão antes de publicar o oficial. Na série diária, o diagnóstico publica como selo de concentração, sem travar a observação.

### 6.5 Série diária de observação (não-oficial)

Os textos definem índice mensal; a série diária é **[Proposta]** já registrada na taxonomia, aqui com a matemática fechada:

- **Janela:** observações com `data_evento` no dia D; se houver menos de 3 grupos no dia, a janela expande para trás até 7 dias corridos, e a publicação declara `janela_dias` usada. Grupo com vários relatos na janela vota uma vez, pela mediana dos seus relatos na janela, reservado à classe mais forte presente na janela.
- **Combinação diária:** mesmas medianas por classe; classes ausentes têm o peso **renormalizado entre as presentes, com os pesos efetivos publicados** — exceção explícita e rotulada da série de observação, proibida no oficial. Sem nenhuma classe, suspende o dia e mostra a última data válida.
- **Rótulos por amostra [Proposta]:** `observacao` (≥3 grupos e ≥2 classes), `indicacao_fraca` (1–2 grupos ou 1 classe só: publica faixa e contagem, sem preço de manchete), `suspensa` (0 grupos na janela de 7 dias). Toda publicação diária carrega grupos por classe, janela, dispersão e o selo “não é o índice oficial”.
- **Corte diário [Proposta]:** janela de coleta fecha em horário fixo por praça (fuso local); relato tardio entra pela `data_evento` na republicação do dia seguinte, nunca reescreve o dia fechado em silêncio.

## 7. Agregações: praça, UF, região, categoria, Brasil

Preço não se agrega tirando média de preço bruto entre praças com amostras e unidades de negociação diferentes. O motor agrega **relativos** e, quando precisa de nível, **mediana ponderada declarada** **[Proposta]**:

- **Nível agregado de produto** (UF, macrorregião, Brasil; por elo): mediana ponderada dos preços de célula válidos, peso = volume comprovado da célula nos últimos 12 meses quando existir; sem volume, peso igual entre células com o selo `peso_igual_sem_volume`. Nunca média simples: uma praça cara e magra não arrasta o país.
- **Variação agregada**: média ponderada dos relativos `Pc,t / Pc,t−1` das células com par válido, pesos fixos do período de vigência (seção 8). É esta variação que encadeia subíndices e o índice.
- **Subíndices** por categoria (GRA/RAI/HOR/PRO/DER/EXT), por macrorregião e por elo: mesma fórmula do índice, recorte e cobertura declarados, suspensão própria. Subíndice parcial de observação pode publicar com cobertura declarada; subíndice oficial segue a regra do oficial.
- **Cobertura** acompanha todo agregado: células válidas / células cadastradas do recorte, grupos por trás e peso coberto. Agregado sem cobertura publicada não sai do motor.

## 8. Cesta, pesos, limites e índice mensal oficial em pontos

### 8.1 Pesos da cesta

Seis critérios **[Léo, 0.1/0.2]**: produção 30%, valor econômico 20%, qualidade dos dados 20%, necessidade de proteção 15%, volume na Rede 10%, importância alimentar 5%. Revisão trimestral, pesos fixos por 3 meses. Admissão proposta nos textos: qualidade ≥ 75% (fração de células-mês válidas em 12 meses), célula válida no último mês, seis insumos documentados e 12 meses de histórico da rede antes da data-base.

**Normalização [Proposta, textos não fecham a fórmula]:** em vez de nota min-max 0–1 (sensível ao produto dominante), cada critério entra como **participação** do produto no total da cesta naquele critério: `nota_c,i = x_c,i / Σ_j x_c,j`, e a pontuação é `S_i = Σ_c peso_c · nota_c,i`; peso-alvo `w_i = S_i / Σ S`. Participação soma 1 por construção, não explode com outlier e é reproduzível a partir dos insumos publicados. Se a calibração preferir o min-max dos textos, a troca é parâmetro versionado com estudo de sensibilidade — não decisão escondida no código.

O peso do alimento se distribui entre suas células (UF/praça) pelo volume comprovado na rede **[Textos]**; sem volume, distribuição igual entre células admitidas, declarada. Peso é, portanto, da **célula** no cálculo do índice, com tetos simultâneos por alimento e por região.

### 8.2 Limites de concentração 15% / 25%

Nenhum alimento > 15% do índice, nenhuma região > 25% **[Léo, 0.1]**, com UF como definição provisória de região para o teto **[0.2]** e conferência também por macrorregião **[Proposta da taxonomia]**.

**Redistribuição [Textos + operacionalização Proposta]:** encontrar pesos `w` que minimizam a divergência de Kullback-Leibler para o peso-alvo `w0` — `min Σ w·ln(w/w0)` — sujeitos a `Σw = 1`, teto por alimento, teto por região/UF e `w ≥ 0`. É a formalização da “programação linear + entropia relativa” citada na Nota Técnica: o resultado é o peso viável mais próximo do alvo, sem zerar produto admitido por capricho numérico. Na v1 em Python stdlib, resolve-se por **ajuste iterativo proporcional com tetos** (water-filling alternado alimento/região até convergir dentro de tolerância declarada), com verificação final dos tetos; solucionador exato (SciPy) é evolução, não pré-requisito. Se inviável — menos de 7 alimentos ou 4 UFs, ou tetos impossíveis — a revisão da cesta **para e publica o motivo** **[Textos]**; o motor nunca relaxa teto em silêncio.

### 8.3 Nível, encadeamento e suspensão do oficial

- Base **1.000 pontos** no mês-base definido em ata após os pré-requisitos dos textos **[Léo]**.
- Variação mensal `R_t = Σ_c w_c · (P_c,t / P_c,t−1 − 1)` sobre as células da cesta; nível `I_t = I_{t−1} · (1 + R_t)` **[Textos]**.
- **Pares para 100% do peso ou suspende** o índice oficial do mês e os elos seguintes, sem repetir preço, sem redistribuir peso no mês, sem ausência virar zero **[Textos]**. A retomada após suspensão **[Proposta]**: o primeiro mês com pares completos publica variação contra o último mês válido, rotulada com o intervalo real decorrido; o nível encadeia dali, e o buraco fica visível na série.
- Pesos novos de revisão trimestral valem contra o último mês anterior **sem mudar o nível** (chain-link) **[Textos]**; entrada/saída de produto só em revisão, com período de sobreposição publicado.
- Fechamento mensal: eventos do mês civil (America/Sao_Paulo), coleta até **18h do quinto dia útil seguinte** **[Léo, 0.2]**; o mensal agrega as **observações do mês**, não a média dos diários.
- Publicação parcial com cobertura mínima (ex.: ≥90% do peso) é **pergunta aberta** (seção 13): se aprovada um dia, nasce como série separada rotulada, nunca como o oficial silenciosamente rebaixado.

**Exemplo ilustrativo** (o dos textos, conferido): arroz 15%/+2%, feijão 12%/+5%, mandioca 10%/−1%, leite 15%/+3%, manga 8%/−4% contribuem `0,30+0,60−0,10+0,45−0,32 = +0,93%` **somente se** os demais 40% variarem zero em conjunto — hipótese de exemplo, jamais regra de cálculo **[Textos]**.

## 9. Spreads, dispersão e indicadores de estresse

Publicados por produto-especificação, período e recorte, sempre com amostra dos dois lados **[Proposta sobre o modelo heterodoxo]**:

- **Basis de origem**: `E3(praça destino) − E1(região origem pareada)`, em R$/unidade canônica e % sobre E1; decomposição em frete/perda/tributos/margem só quando houver dado de cada parcela, resíduo publicado como resíduo.
- **Margem de agregação**: `E2(venda) − E2(compra)`, separada por tipo de agente (cooperativa × atravessador).
- **Margem de varejo**: `E5 − E3`. **Basis geográfico**: `E3(A) − E3(B)` mesma especificação. **Basis de qualidade**: classe A − classe B, mesma praça/elo. **Basis de prazo**: 30/60/90 dias − à vista (curva a termo do físico).
- **Regra de publicação**: spread só publica com os dois elos válidos no mesmo período e especificação compatível; defasagem tolerada entre lados é zero no oficial e declarada na observação. Spread sem par é suspensão própria, não zero.
- **Dispersão da célula**: IQR e MAD dos votos de grupo, em R$ e % do preço; amplitude entre elos/praças. Dispersão com amostra boa é **volatilidade realizada do físico**; com amostra magra é incerteza — por isso dispersão e tamanho de amostra publicam sempre juntos.
- **Volatilidade realizada**: desvio-padrão dos retornos logarítmicos diários da série de observação (janelas de 30/90 dias de publicação, mínimo de dias declarado) e dos retornos mensais oficiais quando houver histórico. Sem histórico, publica “sem histórico”, não número emprestado.
- **Estresse/disponibilidade**: taxa de suspensão do recorte, taxa de relato de disponibilidade zero/quebra, cobertura por região, concentração de fonte (maior fonte como % dos votos `F`). São indicadores de leitura, fora da fórmula do preço.

## 10. Perecibilidade e clima: covariável, nunca ajuste

- Cadastro da especificação ganha, quando conhecido: janela típica de colheita por região, vida útil pós-colheita e **meia-vida comercial**; relato pode carregar idade pós-colheita, e idade muito distinta é especificação distinta ou estrato declarado — colhido há cinco dias não é o mesmo bem que colhido hoje **[modelo heterodoxo]**.
- Clima por praça/dia (chuva acumulada, temperatura, graus-dia, vento, geada, radiação quando disponível) entra como **covariável publicada ao lado** do preço e como evento datado de choque; **nunca** corrige, suaviza ou projeta o preço de referência. Modelo explicativo (efeitos aleatórios grupo/praça, clima→dispersão) é camada analítica separada, com incerteza declarada, fora do cálculo oficial.
- Distribuição de qualidade reportada (classe A/B/refugo) publica por célula: é o canal pelo qual clima aparece no dado sem contaminar a mediana.

## 11. Saídas e API

Tudo que sai carrega: valor, unidade, período, data/hora de publicação, versão da metodologia, amostra (grupos por classe), dispersão, cobertura, estado/selo e link para a definição. Sem esses metadados, o número não sai.

| Saída | Conteúdo mínimo |
|---|---|
| Célula (diária) | preço de observação ou suspensão, janela usada, grupos N/O/F/D, pesos efetivos, dispersão, última data válida, selo não-oficial |
| Célula (mensal) | preço de referência oficial ou suspensão, método (principal/inicial), grupos por classe, extremos retidos (contagem), versão |
| Produto/praça/categoria/região | nível agregado, variação 7/30 dias e mensal, cobertura, células publicando/suspensas |
| Índice e subíndices | nível em pontos, variação, contribuições por alimento/região, pesos vigentes, cobertura do peso, correções |
| Spreads | valor absoluto e %, lados e amostras, período, suspensão quando sem par |
| Boletim mensal | tudo acima em documento fechado, com limitações declaradas e ata de liberação |

API pública de leitura versionada (`/api/v1/...`) com paginação estável por cursor, limite de uso e os mesmos selos da página — API não é atalho para número sem contexto. Público é agregado, mediana e contagem; observação individual identificável, prova de negócio e dado pessoal **nunca** são públicos **[Textos]**.

## 12. Reprodutibilidade, auditoria e testes

- **Bruto imutável**: observação original com hash SHA-256 do documento/conteúdo, permissão de uso e proveniência; correção é versão nova encadeada.
- **Hash do cálculo**: SHA-256 sobre JSON canônico de (ids e versões das observações usadas, parâmetros, versão da metodologia, versão do código). Republicar o mesmo fechamento reproduz o mesmo hash; hash diferente sem correção registrada é incidente.
- **Segundo revisor** reproduz o fechamento a partir do bruto em ambiente limpo e só então assina **[Léo, 0.2]**; divergência trava a publicação oficial.
- **Trilha de decisão**: retenções, exclusões, reintegrações, conflitos declarados e atas ligados ao fechamento que afetaram.

### 12.1 Os 14 testes dos textos, mapeados

A síntese registra que a Nota Técnica 0.2 executou **14 cenários de consistência** nas categorias aritmética, bloqueios, viabilidade e extremos, sem enumerá-los um a um. A lista abaixo é, portanto, **[Proposta] de reconstrução fiel às categorias e às regras citadas** — a conferir contra a p.12 da 0.2 antes de virar suíte oficial:

| # | Categoria | Cenário e esperado |
|---|---|---|
| T01 | Aritmética | Exemplo da cesta (seção 8.3) reproduz +0,93% sob a hipótese declarada |
| T02 | Aritmética | Principal 70/20/5/5 e inicial 50/30/20 com medianas conhecidas batem à mão |
| T03 | Aritmética | Mediana de grupo com nº par de observações e mediana de classe com nº par de grupos seguem a convenção declarada |
| T04 | Bloqueio | Classe abaixo do mínimo ⇒ célula não publica oficial; peso não é repartido |
| T05 | Bloqueio | Sem par válido ⇒ variação da célula suspende; ausência não vira zero |
| T06 | Bloqueio | Par faltante em qualquer peso da cesta ⇒ índice oficial suspende |
| T07 | Bloqueio | Caixa sem peso líquido comprovado não normaliza e não entra na mediana |
| T08 | Bloqueio | Grupo com N e D no mesmo período vota só em N; republicação de F conta uma vez |
| T09 | Viabilidade | Cesta com 12 alimentos em 3 UFs é inviável nos tetos 15%/25% e a revisão para |
| T10 | Viabilidade | Redistribuição respeita tetos simultâneos e soma 100% |
| T11 | Viabilidade | Menos de 7 alimentos ou 4 UFs ⇒ inviável declarado, sem relaxar teto |
| T12 | Extremos | Voto além de 3×1,4826×MAD é retido; sem MAD válido, desvio >20% retém |
| T13 | Extremos | Extremo retido derrubando o mínimo suspende/rebaixa a célula, sem substituir pela mediana |
| T14 | Transição | Principal só após 3 meses de mínimos; variação com métodos diferentes nas pontas é bloqueada/recálculada no denominador comparável |

### 12.2 Testes novos do motor **[Proposta]**

- Determinismo: mesmo bruto + parâmetros ⇒ mesmo hash e mesmos valores, em duas execuções limpas.
- Diária: janela expande até 7 dias só com <3 grupos; renormalização de pesos publica os pesos efetivos; 1 grupo gera `indicacao_fraca` sem preço de manchete.
- Spread sem um dos lados suspende; spread com especificações distintas é rejeitado na montagem.
- Leave-one-group-out >5% trava o oficial em revisão; na diária vira selo.
- Correção pós-publicação gera versão nova e preserva a anterior consultável.
- Unidade: as grafias cadastradas convertem com o fator certo; grafia desconhecida e faixa de peso ficam em quarentena contável.
- Concentração: snapshot tipo Store/Broker (Sul dominante) não vira “Brasil” sem cobertura declarada; agregado publica a concentração.
- Fronteiriços do cadastro (genéricos pecuários × específicos) não duplicam célula nem peso.

## 13. Estrutura de implementação sugerida (Python, stdlib primeiro)

Sem escrever o motor inteiro aqui — assinaturas e responsabilidades para a v1 nascer testável, sem dependência externa:

```text
indice_akin/
  modelos.py      # dataclasses: Observacao, Celula, VotoGrupo, PrecoCelula, Parametros
  cadastros.py    # carrega e valida produtos.json, pracas, especificacoes, fontes, unidades
  ingestao.py     # bruto -> Observacao imutavel + hash; deduplicacao por documento
  validacao.py    # regras de rejeicao/retencao com motivo (secao 4.2)
  unidades.py     # registro de grafias, conversao com prova, quarentena
  normalizacao.py # preco canonico a partir de valor/quantidade/frete/tributos/descontos
  celula.py       # votos por grupo, medianas por classe, extremos, metodos, suspensao
  diaria.py       # janela de observacao, rotulos por amostra, renormalizacao declarada
  agregacao.py    # mediana ponderada de nivel, relativos ponderados, cobertura
  cesta.py        # pontuacao dos seis criterios, tetos 15%/25%, redistribuicao
  indice.py       # variacao mensal, encadeamento base 1.000, suspensao e retomada
  spreads.py      # basis por elo/praca/qualidade/prazo, dispersao, volatilidade, estresse
  publicacao.py   # boletim, JSON da API, selos e metadados obrigatorios
  auditoria.py    # hash do calculo, trilha de decisao, reproducao por segundo revisor
tests/
  test_textos_14.py   # T01-T14 da secao 12.1
  test_motor.py       # testes novos da secao 12.2
data/
  produtos.json       # ja existe (92 produtos)
  parametros.json     # minimos, pesos, limiares, janelas - versionado
```

Assinaturas principais **[Proposta]**:

```python
def normalizar(obs: Observacao, cadastros: Cadastros) -> ObservacaoNormalizada | Retencao: ...
def votos_da_celula(obs_validas: list[Observacao], periodo: Periodo) -> dict[Classe, list[VotoGrupo]]: ...
def preco_celula_mensal(votos, historico_metodo, params) -> PrecoCelula | Suspensao: ...
def preco_celula_diario(votos_janela, janela_dias: int, params) -> ObservacaoDiaria | Suspensao: ...
def sinalizar_extremos(votos_classe: list[VotoGrupo], params) -> tuple[list[VotoGrupo], list[Retencao]]: ...
def pesos_da_cesta(insumos, params) -> Pesos | Inviavel: ...        # tetos 15%/25%
def variacao_indice(pares: list[ParCelula], pesos) -> float | Suspensao: ...
def spread(celula_a: PrecoCelula, celula_b: PrecoCelula) -> Spread | Suspensao: ...
def hash_do_fechamento(entradas, params, versao_codigo: str) -> str: ...
```

Pseudocódigo do coração — preço mensal da célula:

```text
funcao preco_celula_mensal(observacoes, periodo, historico, params):
    validas  = [o para o em observacoes se o.estado == valida]
    votos    = agrupar_por_grupo_e_classe(validas)      # grupo na classe mais forte
    para cada classe em {N, O, F, D}:
        votos[classe] = mediana_por_grupo(votos[classe])
        votos[classe], retidos = sinalizar_extremos(votos[classe], params)
    metodo = decidir_metodo(votos, historico, params)   # principal / inicial / nenhum
    se metodo == nenhum ou alguma classe abaixo do minimo:
        retorna Suspensao(motivo, grupos_por_classe, retidos)
    medianas = {classe: mediana(votos[classe])}
    preco = soma(peso[metodo][classe] * medianas[classe])
    influencia = leave_one_group_out(votos, metodo)     # >5% trava p/ revisao
    retorna PrecoCelula(preco, metodo, medianas, grupos, dispersao, influencia)
```

Regras de código: dinheiro e preço em `Decimal`, nunca `float` no caminho oficial; ordenação estável em toda mediana; nenhum acesso a relógio/rede dentro do cálculo (tempo e dado entram como entrada) para a reprodução ser exata.

## 14. O que fica fora da v1

- Coleta automática de boletins e direitos de uso das fontes públicas (o motor recebe observação já permissionada; negociar fonte é frente separada).
- Cadastro completo de praças/especificações de todos os 92 × todas as praças (o motor aceita o cadastro que existir e mostra o buraco).
- Modelo estatístico de efeitos aleatórios, previsão de safra/preço e derivativo climático (camada analítica posterior).
- Perpétuo, margem e clearing (ARM consome a série; não mora neste motor).
- Publicação parcial do oficial com cobertura mínima, até decisão expressa.
- Token, remuneração automática de informante e qualquer promessa de rendimento.

## 15. Perguntas para o Léo decidir (máx. 6)

1. **Referência principal:** o mensal oficial continua âncora no atacado **E3** como nos textos, com a porteira **E1** como série irmã — ou a porteira vira a referência principal da casa?
2. **Diária com renormalização:** aprova a série diária renormalizar pesos entre classes presentes, com selo e pesos efetivos publicados, ou prefere diária só com os quatro estratos completos (publica bem menos, mas sem exceção à regra)?
3. **Suspensão total do oficial:** mantém “um par faltante derruba o mês” ou autoriza, no futuro, série parcial rotulada com cobertura mínima declarada ao lado do oficial suspenso?
4. **Açaí na cesta:** entra na cesta oficial quando tiver especificação/praça/fonte, ou fica como foco fora da cesta, com série própria e spread, até amadurecer?
5. **Normalização dos pesos:** participação no total por critério (proposta da seção 8.1) ou nota min-max 0–1 dos textos, com estudo de sensibilidade?
6. **Praças e especificações primeiro:** quais praças entram no cadastro inicial de cada produto da cesta + açaí, e quem valida especificação/qualidade (agronomia) antes de a célula existir?

## 16. Resumo em uma frase

O motor é uma máquina de recusar número sem evidência: observação imutável entra, grupo independente vota pela evidência mais forte, mediana por estrato combina 70/20/5/5, célula sem amostra suspende à vista de todos, e o índice em pontos só anda quando todos os pares andam — o resto, spread, dispersão e clima, publica ao lado para o mercado quantitativo ler a estrutura inteira, não só o preço.
