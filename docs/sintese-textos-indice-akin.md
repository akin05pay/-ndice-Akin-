# Síntese dos textos do Índice AKIN — leitura para discussão de metodologia

Preparada em 26/12/2026 a partir dos 4 PDFs enviados pelo Léo. É uma leitura de trabalho para o repositório `akin05pay/-ndice-Akin-`: resume o que os textos já definem, aponta o que falta para virar código e separa, em cada proposta, o que é **texto do Léo** do que é **proposta desta síntese**. Nenhum push foi feito e nenhum repositório antigo foi tocado.

**Siglas usadas nas citações**

- **[0.1]** = *Índice Akin Brasil de Alimentos Reais — Documento 0.1, Metodologia Inicial* (24 pp.)
- **[0.2]** = *Nota Técnica do Índice Akin Brasil de Alimentos Reais — Versão 0.2* (13 pp., 14/12/2026)

---

## 1. Inventário dos 4 documentos

| # | Arquivo recebido | Título / versão | Data | Páginas | Natureza |
|---|---|---|---|---|---|
| 1 | Documento regulatório interno | — | — | — | **Não é metodologia do índice de preços** e, por ser confidencial, não é reproduzido neste repositório público. |
| 2 | `Nota-Tecnica-Indice-Akin-Brasil-v0.2.pdf` | Nota Técnica do Índice Akin Brasil de Alimentos Reais — v0.2, minuta para revisão | 14/12/2026 [0.2, p.1] | 13 | Revisão técnica da 0.1: confere planilhas Agrolink, formaliza cálculo, propõe mínimos, governança, testes e condições de divulgação. Recomendação central: **manter o índice em fase experimental** [0.2, p.1]. |
| 3 | `Indice-Akin-Brasil-de-Alimentos-Reais__1.pdf` | Índice Akin Brasil de Alimentos Reais — Documento 0.1, Metodologia Inicial | arquivo gerado em 14/12/2026 (metadados); sem data no corpo | 24 | Documento de tese/metodologia inicial em formato de apresentação: missão, problema, cesta, fórmulas em alto nível, crédito, proteção, fundo, governança e roteiro [0.1, pp.1–24]. |
| 4 | `Indice-Akin-Brasil-de-Alimentos-Reais.pdf` | Idem, Documento 0.1 | arquivo gerado em 20/06/2026 (metadados) | 24 | **Mesmo documento 0.1**, exportação anterior. |

### Relação entre eles e duplicidade dos dois de 24 páginas

- Os documentos 3 e 4 são **o mesmo texto 0.1**: conferência página a página mostra conteúdo idêntico, com diferenças apenas de quebra de linha nos títulos e de imagens embutidas (a exportação de dezembro, doc. 3, traz mais imagens; a de junho, doc. 4, é mais leve em imagens e maior em bytes). Não há divergência metodológica entre eles. A própria 0.2 cita como fonte o arquivo `_1_` (doc. 3), identificando-o como “Versão 0.1, 24 páginas” [0.2, p.13]. **Para o repo, basta guardar uma cópia canônica da 0.1** (proposta: a do doc. 3, por ser a referenciada pela 0.2).
- A **0.2 é a evolução técnica da 0.1**: ela declara o que vem da 0.1 (base de 1.000 pontos, dois métodos de preço, seis critérios de peso, limites de concentração, revisão trimestral), o que foi conferido nos arquivos e o que é proposta nova (recorte de mercado, amostras mínimas, extremos, transição de método, normalização, redistribuição, suspensão) [0.2, p.1]. Ou seja: **a 0.1 é a tese; a 0.2 é a primeira tentativa de torná-la calculável e auditável** — e conclui que ainda não dá para divulgar.
- Um dos arquivos recebidos é de outra trilha (controle regulatório interno) e não define cesta, preço, fórmula nem governança do índice de alimentos. Seu valor para esta discussão é indireto: a disciplina de evidência (IDs, hash, dono, status, “PDF existir não basta; precisa evidência de execução e amostra”) que a metodologia do índice também vai precisar. **Esse documento confidencial não entra neste repositório público.**

---

## 2. A metodologia como está escrita

### 2.1 Definição e finalidade

- O Índice Akin Brasil é apresentado como uma **régua brasileira para preço, oferta, safra, crédito e proteção de alimentos ainda não negociados em bolsa** [0.1, p.1], para dar ao produtor uma referência auditável, poder de negociação e base para crédito e contratos de proteção [0.1, pp.2–3, 19–20].
- A 0.1 diz que ele mede **cinco dimensões** — preço, volume, safra futura, capacidade produtiva e risco [0.1, p.7] — e se organiza em quatro peças: Rede Akin de Preços, Preço de Referência Akin, Nota Akin de Independência e Proteção e Matriz de Equivalência Produtiva [0.1, p.6].
- A 0.2 corrige o alcance: **a série em pontos mede só variações de preço**; volume pode informar pesos; safra futura, capacidade e risco exigem indicadores próprios, com horizonte e incerteza identificados; Nota e Matriz devem ser validadas separadamente [0.2, p.13]. Esta é, na leitura desta síntese, a definição que deve valer daqui pra frente.

### 2.2 Cesta / produtos

- A cesta inicial tem **12 a 15 produtos** [0.1, p.14]. Os 14 nomeados são: arroz, feijão, mandioca; leite, ovos; batata, tomate, cebola; banana, manga, abacate; fécula de mandioca, tomate industrial e cacau [0.1, p.14].
- Há **subíndices** por grupo/público (produto, região, cesta da indústria, índice amplo), sem composição detalhada [0.1, p.15].
- A triagem da 0.2 nas planilhas Agrolink achou correspondência apenas **nominal** para 12 dos 14 grupos; faltam rótulos explícitos de **fécula de mandioca** e **tomate industrial**, e a nota veda substituir fécula por farinha/raiz ou tomate industrial por tomate longa-vida [0.2, p.3].
- **Açaí não aparece nos textos** — nem na cesta, nem como exemplo. O exemplo prático da 0.1 é a **manga do Vale do São Francisco com entrega em 30 dias** [0.1, p.18]. (O açaí entrou na conversa como foco da futura corretora; encaixá-lo é decisão nova, não está na metodologia escrita.)

### 2.3 Fontes de preço e Rede Akin

- A **Rede Akin de Preços** recebe dados de agricultores, cooperativas, indústria/compradores e fontes públicas (Conab, IBGE, Cepea/Esalq, Agrolink e Ceasas) [0.1, pp.8–9].
- Os dados são classificados por força: **negócio comprovado** (nota/contrato/recibo), **oferta firme**, **preço informado**, **preço público** e **previsão de safra** (esta para risco/prazo, não para o preço) [0.1, p.10]. Dado sem fonte verificável não entra no cálculo principal [0.1, p.10].
- A 0.2 transforma as classes em **N** (negócios), **O** (ofertas firmes de venda), **F** (fontes públicas) e **D** (informados por participante verificado), com evidência mínima e **mínimo de grupos independentes por célula/mês**: N≥5, O≥3, F≥2, D≥3 no método principal; O≥3, F≥2, D≥3 no inicial [0.2, p.5]. Ofertas de **compra** e previsões de safra ficam fora do preço, para análise separada [0.2, p.5].
- Evidência real conferida: três planilhas Agrolink com **78.187 linhas** (jan/2000–ago/2024, 26 UFs, 247 rótulos de produto, nenhuma linha do Amazonas), das quais saem 9.496 cópias excedentes, **104 chaves locais divergentes** (mês+produto+UF com dois pares de valores, todas em ago/2024) e 309 chaves nacionais com mais de um valor [0.2, p.2]. A decisão de tratamento é preservar versões, não tirar média nem escolher pela ordem das linhas, e confirmar a edição válida com a fonte [0.2, p.2]. Conclusão dura da 0.2: **a Agrolink isolada não atende aos mínimos de nenhum dos dois métodos** [0.2, p.5].

### 2.4 Praças, célula e recorte comercial

- Na 0.1, o Preço de Referência é calculado **por produto, região e prazo de entrega** [0.1, pp.6, 11, 18], sem definir “região” nem os prazos.
- A 0.2 propõe o recorte piloto: **preço mensal de venda no atacado, à vista, em reais, entregue em praça definida, com entrega de 0 a 7 dias** após venda/oferta; a **célula** é alimento com especificação fixa × UF de destino, com **uma praça escolhida por alimento e UF** no cadastro trimestral, justificativa e código registrados antes da coleta; a UF é a definição provisória de região para o teto de 25% [0.2, p.4]. Produtor, beneficiador e atacado ficam em séries próprias; entrega em 30 dias é série separada [0.2, p.4]. Ou seja: o exemplo “manga 30 dias” da 0.1 **não** é a série piloto da 0.2.

### 2.5 Normalização de unidades e cadastro da observação

- A 0.1 não detalha normalização. A 0.2 exige cadastro mínimo por observação em seis blocos (identidade/grupo econômico, proveniência com permissão de uso e hash, mercadoria com variedade/classe/calibre/embalagem, mercado com praça/origem/destino/etapa/prazo/pagamento, valor e volume com frete/tributos/descontos, tempo com fuso) [0.2, p.4].
- Padronização: dividir o valor entregue, com tributos e líquido de descontos, pela quantidade líquida, em **R$/kg, R$/litro ou R$/dúzia**; toda conversão exige prova (ex.: caixa de banana de 20/22 kg só converte com peso líquido comprovado); frete só soma se estiver fora do preço e for verificável [0.2, p.4]. Variedades ficam em códigos separados até validação agronômica (banana Prata, Prata Anã, Nanica e Caturra não se misturam) [0.2, p.3].
- Fechamento: eventos agrupados por **mês civil** (America/Sao_Paulo), coleta fechando às **18h do quinto dia útil seguinte** [0.2, p.4]. Frequência do índice, portanto, é **mensal** nos textos — ponto importante para a mesa de trade, que precisaria de referência mais frequente (ver §4).

### 2.6 Cálculo do Preço de Referência

- Fórmulas da 0.1 [0.1, p.11], formalizadas na 0.2 [0.2, p.5]:
  - **Principal:** `P = 0,70·N + 0,20·O + 0,05·F + 0,05·D`
  - **Inicial:** `P = 0,50·O + 0,30·F + 0,20·D`
  - A divisão do bloco de 10% da 0.1 em 5% F + 5% D é **proposta de teste** da 0.2 [0.2, p.5].
- Cada letra é a **mediana dos grupos independentes** da classe; cada grupo entra com a mediana das suas observações válidas [0.2, p.5]. Independência: operação contada uma vez, partes relacionadas excluídas, cada grupo reservado à sua evidência mais forte (N > O > D), republicações removidas de F [0.2, p.5].
- **Extremos:** sinalização por MAD (com ≥5 grupos e MAD>0, alerta acima de 3×1,4826×MAD) ou, nos demais casos, desvio >20% da mediana; dado sinalizado fica retido para revisão documental, sem substituição pela mediana [0.2, p.5].
- **Transição de método:** principal só após 3 meses consecutivos com todos os mínimos; senão, inicial exigindo mínimos no mês atual e no anterior; variação calculada com o mesmo método nas duas pontas; **sem par válido, a célula suspende**; é vedado repartir peso de classe ausente [0.2, p.5].

### 2.7 Pesos da cesta, limites e índice em pontos

- Seis critérios de peso da 0.1 [0.1, p.13], com medidas propostas na 0.2 [0.2, p.6]: produção 30% (toneladas, média de 3 anos oficiais), valor econômico 20%, qualidade dos dados 20% (fração de células-mês com preço validado em 12 meses), necessidade de proteção 15% (fração do volume sem cobertura, via pesquisa), volume na Rede Akin 10% (vendas comprovadas deduplicadas em 12 meses), importância alimentar 5% (aquisição domiciliar per capita da POF). Pontuação `Si` é a soma ponderada das notas normalizadas 0–1; peso-alvo é `Si/ΣS` [0.2, p.6].
- Admissão proposta: qualidade ≥75%, célula válida no último mês, os seis insumos documentados; faltando critério, o produto fica pendente; a rede precisa de **12 meses de histórico antes da data-base** [0.2, p.6]. Revisão **trimestral**, pesos fixos por 3 meses [0.1, p.13; 0.2, p.6].
- **Limites simultâneos:** nenhum alimento >15%, nenhuma região/UF >25% [0.1, p.13]. A 0.2 distribui o peso do alimento entre UFs pelo volume comprovado na rede e resolve a redistribuição por programação linear + entropia relativa, com solução única e conferência numérica; se inviável (ex.: 12 alimentos em 3 UFs), a revisão da cesta para [0.2, p.7]. São necessários ao menos 7 alimentos e 4 UFs para somar 100%, e o piloto exige 12–15 alimentos [0.2, p.7].
- **Índice em pontos:** base **1.000 pontos** [0.1, p.12]; variação mensal `Rt = Σ wc·(Pc,t/Pc,t−1 − 1)` e nível `It = It−1·(1+Rt)`, com pesos somando 1 [0.2, p.8]. O exemplo da 0.1 (arroz 15%/+2%, feijão 12%/+5%, mandioca 10%/−1%, leite 15%/+3%, manga 8%/−4% → +0,93% → 1.009,3 pontos) confere **só sob a hipótese** de que os demais 40% variam zero em conjunto — hipótese que não autoriza tratar ausência como variação zero [0.2, p.8].
- Continuidade: pesos novos valem contra o último mês anterior sem mudar o nível; troca de método recalcula só o denominador comparável; **exigem-se pares válidos para 100% do peso** — faltando um par, suspende o resultado e os elos seguintes, sem repetir preço nem redistribuir peso no mês [0.2, p.8]. Exibição com duas casas decimais [0.2, p.8].

### 2.8 Nota de Proteção e Matriz de Equivalência (peças separadas)

- **Nota Akin de Independência e Proteção** (0–100): produção 20%, valor econômico 15%, importância alimentar 15%, falta de proteção 15%, variação de preço 15%, qualidade dos dados 10%, capacidade de expansão 10% [0.1, p.16]. A 0.2 define como medir volatilidade (desvio-padrão de 24 retornos logarítmicos, 25 níveis) e expansão (produção adicional viável com laudo), manda registrar “sem nota” sem histórico/laudo e reinterpreta as faixas: 80–100 não é “pronto para produto financeiro” como diz a 0.1, e sim “submeter a análise técnica, jurídica e de risco” — a nota não autoriza nada [0.2, p.9].
- **Matriz de Equivalência Produtiva:** compara regiões substitutas por qualidade, safra, distância, frete, perda, capacidade, preço e risco climático [0.1, p.17]. A 0.2 formaliza custo por unidade aproveitável `Cr = (Pr+Fr+Kr)/(1−Lr)`, volume líquido e cobertura do pedido, separando rotas integrais/parciais/inviáveis; para a manga do Vale do São Francisco em 30 dias, os arquivos atuais **não permitem** escolher rota nem calcular o diferencial [0.2, p.10].

### 2.9 Governança, evidências e asseguração

- A 0.1 promete comitê de metodologia independente, regras públicas, revisão trimestral, auditoria de dados com penalidade/removal de quem envia dado falso e **separação de funções** (quem calcula não negocia produtos baseados no índice), adotando os princípios da IOSCO como guia [0.1, p.22].
- A 0.2 detalha papéis (cadastro/coleta, validação independente, equipe de cálculo, segundo revisor que reproduz o cálculo, comitê que aprova em ata e declara conflitos), controles anti-influência (vínculos entre partes, ofertas canceladas, envios coordenados, diagnóstico retirando um grupo por vez com revisão se o preço mexer >5%), política de correção pós-divulgação com preservação da versão anterior e trilha de auditoria completa (originais, hashes, IDs pseudonimizados, versões, decisões) [0.2, p.11]. E ressalva: IOSCO é orientação institucional, **a nota não certifica conformidade** [0.2, p.11].
- Condições para divulgar, em 5 etapas com decisão registrada: fontes (direitos de uso e divergências da Agrolink), cadastro (especificações, praças, grupos independentes), calibração (mínimos, divisão dos 10%, limites de alerta, sensibilidade), cesta/série (histórico, insumos, viabilidade, mês-base em ata) e liberação (reprodução por segundo responsável, cobertura e limitações declaradas) [0.2, p.13].
- Testes: 14 cenários de consistência reproduziram o esperado (aritmética, bloqueios, viabilidade, extremos), verificados em Python/NumPy/SciPy; eles **não** validam representatividade, estabilidade de parâmetros nem qualidade das fontes [0.2, p.12].
- Padrão de evidência a aproveitar: cada item com ID, origem, dono, requisito, localização, integridade (hash) e status; e a regra de que documento em PDF não é evidência de execução. Não confundir asseguração regulatória da companhia com asseguração do índice de alimentos em material público.

---

## 3. O que está maduro, o que está vago/contraditório e o que falta para virar código

### Maduro e aproveitável (texto do Léo, principalmente via 0.2)

1. **A arquitetura em camadas**: Rede → Preço de Referência por célula → cesta ponderada → índice em pontos, com Nota e Matriz como produtos separados [0.1, p.6; 0.2, p.13].
2. **Hierarquia de evidência** N/O/F/D com pesos e a ideia de mediana por grupo independente — é a defesa central contra manipulação e contra um informante grande dominar o preço [0.1, pp.10–11; 0.2, p.5].
3. **Regras de bloqueio honestas**: sem par válido suspende; não reparte peso de classe ausente; não repete preço; ausência não vira zero [0.2, pp.5, 8]. Isso é o que separa índice de simulação.
4. **Cadastro mínimo da observação e normalização** com prova de conversão [0.2, p.4] — já é quase um esquema de banco de dados.
5. **Limites de concentração simultâneos** (15%/25%) com método de redistribuição bem definido e teste de inviabilidade [0.2, p.7].
6. **Governança desenhada** com segundo revisor, correção versionada e trilha de auditoria [0.2, p.11], e **testes de consistência** já especificados [0.2, p.12] — viram suíte de testes do código quase direto.
7. **Diagnóstico dos dados existentes** (Agrolink): duplicatas, divergências, buracos de cobertura e o caso banana mostrando que nome de produto não é série [0.2, pp.2–3].

### Vago, contraditório ou em tensão

1. **Frequência**: os textos definem índice **mensal** com fechamento no 5º dia útil [0.2, p.4], mas a ambição declarada (mesa de trade, bots, perpétuos, orquestração diária do preço) precisa de referência **diária ou intradiária**. Os textos não tratam dessa ponte; um perpétuo liquidando contra um índice mensal não fecha.
2. **Prazo de entrega**: a 0.1 vende o preço “por prazo” e exemplifica 30 dias [0.1, pp.11, 18]; a 0.2 piloto é 0–7 dias e empurra 30 dias para série separada [0.2, p.4]. Qual prazo é o produto? Crédito e proteção pedem prazos futuros; o piloto mede à vista.
3. **Cinco dimensões vs. preço**: a 0.1 promete medir volume/safra/capacidade/risco [0.1, p.7]; a 0.2 reduz a série em pontos a preço e manda o resto para indicadores próprios [0.2, p.13]. Falta decidir se esses indicadores entram no escopo agora ou depois — e não prometer no site o que a série não mede.
4. **Mínimos de grupos são altos para começar do zero**: método principal pede 13 grupos independentes por célula/mês (5N+3O+2F+3D) e o inicial, 8 (3O+2F+3D) [0.2, p.5]. Multiplicado por 12–15 alimentos × várias UFs, é uma rede que ainda não existe. Some-se a exigência de 12 meses de histórico da rede antes da data-base [0.2, p.6] e pares para 100% do peso [0.2, p.8]: do jeito que está, **o índice nacional não nasce em menos de um ano** — o que pode ser correto, mas precisa ser escolha consciente, não surpresa.
5. **Suspensão total por um par faltante** [0.2, p.8] é íntegro, mas frágil: uma célula sem dado derruba o mês inteiro e os elos seguintes. Não há regra de contingência (ex.: publicar com cobertura declarada, ou subíndice parcial) — a 0.2 prefere não publicar, e isso tem custo de produto.
6. **Critérios de peso com insumos difíceis**: “necessidade de proteção” via pesquisa com produtores e “volume na Rede” pressupõem a rede operando [0.2, p.6]; normalização pelo maior valor da cesta é sensível a um produto dominante; e há risco de dupla contagem entre critérios (a 0.2 já evita parte disso na Nota, usando só H na cesta [0.2, p.9]).
7. **Subíndices sem definição** [0.1, p.15]: composição, pesos próprios ou recorte do principal, frequência — nada definido.
8. **Cesta sem açaí e com dois itens sem dado** (fécula, tomate industrial) [0.2, p.3]: a cesta escrita não cobre o produto-foco da corretora nem fecha com as fontes atuais.
9. **Crédito/proteção/fundo à frente da régua**: a 0.1 já desenha fundo estruturado em camadas e caixa de liquidez [0.1, p.21] antes de existir um único preço validado. A 0.2 puxa o freio (experimental, sem data-base, sem cotação) [0.2, p.1]. O material público precisa seguir a 0.2, não a 0.1.
10. **Independência vs. ecossistema**: quem calcula não pode negociar [0.1, p.22; 0.2, p.11], mas o mesmo grupo quer operar marketplace, mesa com bots próprios e clearing. Os textos não resolvem esse conflito estrutural — ele é o ponto mais sensível para um fundo/investidor diligente.

### O que falta para virar código (coleta, cálculo auditável, publicação)

- **Coleta**: canal de entrada da Rede (formulário/API/planilha), credenciamento de informantes, verificação documental de N/O, deduplicação por lote, direitos de uso das fontes públicas (Agrolink, Cepea, Ceasas) e rotina de ingestão com hash do original [0.2, pp.4, 11, 13].
- **Cadastro-mestre**: dicionário de produtos/variedades/especificações, praças por UF, unidades e fatores de conversão comprovados, calendário de fechamento [0.2, p.4].
- **Cálculo**: implementação versionada das fórmulas (preço por célula, extremos, transição, pesos, redistribuição com solucionador, índice em pontos), com os 14 testes da 0.2 como suíte automatizada e reprodução por segundo revisor [0.2, pp.5–8, 12].
- **Publicação**: formato do boletim (nível, variação, contribuições, cobertura, células suspensas, versão da metodologia), política de correção com identificadores, e o que é público vs. restrito (provas comerciais nunca públicas; só agregados autorizados) [0.2, pp.8, 11].
- **Operação**: donos de cada papel, atas do comitê, registro de conflitos, SLA de fechamento mensal e plano para mês suspenso [0.2, pp.11, 13].

---

## 4. Riscos e perguntas para o Léo decidir (máx. 8, em ordem)

1. **Frequência e uso**: o Índice nasce mensal (como está escrito) e a mesa de trade espera, ou já desenhamos duas séries — referência mensal oficial + série diária de observação para a mesa? Sem isso, derivativo/perpétuo não tem contra o que liquidar.
2. **Primeiro produto e primeira praça**: começamos por uma célula-piloto (recomendação da 0.2: validar coleta numa praça, sem representar o país [0.2, p.13]) — qual produto/praça? Banana tem o caso estudado, mas cobertura fraca [0.2, p.3]; manga tem o exemplo e sazonalidade forte [0.1, p.18]; açaí é teu foco, mas está fora dos textos e sem fonte mapeada.
3. **Açaí entra na cesta?** Se sim, com qual especificação (fruto, polpa, tipo), qual praça e qual fonte inicial — sabendo que ele provavelmente reprova nos critérios de qualidade de dado no começo.
4. **Mínimos de grupos**: mantemos 13/8 grupos independentes por célula (íntegro, mas lento) ou criamos um degrau anterior, “série de observação” com fontes públicas, claramente rotulada como não-oficial, enquanto a Rede nasce?
5. **Suspensão total**: aceitamos meses sem índice por um par faltante, ou definimos publicação parcial com cobertura mínima declarada (ex.: ≥90% do peso) e regra pública para o restante?
6. **Independência**: quem calcula o Índice pode ser do mesmo grupo que opera marketplace e mesa com bots? Se sim, qual separação (pessoas, comitê externo, auditoria) a gente assume desde o dia um para sustentar a tese perante fundo?
7. **Fontes públicas e direitos**: Agrolink/Cepea/Ceasas entram com que permissão e custo? A 0.2 condiciona a divulgação a confirmar direitos, origem e edição [0.2, p.13] — quem negocia isso?
8. **O que vai para o repo público**: metodologia e código abertos desde já (tese de transparência) ou repo público só com a discussão e os dados/provas fora? Documentos confidenciais ficam fora do GitHub público.

---

## 5. Proposta de estrutura inicial do repo `-ndice-Akin-` (sem executar push)

Proposta desta síntese, coerente com a 0.2 (metodologia pública, provas restritas):

```text
-ndice-Akin-/
  README.md                  # o que é, estado experimental, como participar da discussão
  docs/
    00-tese.md               # resumo da 0.1 (missão, problema, cesta) com link p/ PDF
    01-metodologia.md        # versão viva da metodologia (a partir da 0.2), com changelog
    02-cadastro-observacao.md# dicionário de dados: célula, classes N/O/F/D, campos [0.2 p.4]
    03-governanca.md         # papéis, comitê, conflitos, correção [0.2 p.11]
    04-decisoes.md           # ata viva das decisões do Léo (as 8 perguntas acima)
    fontes/                  # ficha por fonte: origem, permissão, edição, limitações
  dados/
    exemplos/                # dados sintéticos/de exemplo (nunca prova comercial)
    series-observacao/       # séries públicas de observação, rotuladas não-oficiais
  calculo/
    README.md                # como reproduzir
    src/                     # preço por célula, extremos, pesos, redistribuição, pontos
    testes/                  # os 14 cenários da 0.2 [p.12] como testes automatizados
  boletins/
    modelo.md                # modelo de boletim mensal com cobertura e suspensões
  historico/
    documento-0.1.pdf        # cópia canônica única da 0.1
    nota-tecnica-0.2.pdf
```

Fora do repo público: qualquer evidência comercial/regulatória confidencial, provas de negócios, dados pessoais de informantes e chaves de acesso às fontes.

---

## 6. Proposta de Índice mínimo viável “bruto”

**Do texto do Léo:** manter experimental até validar [0.2, p.1]; começar pequeno, confiável e auditável [0.1, pp.14, 23]; validar um cadastro comercial e testar coleta independente **numa praça**, aceitando que uma série local valida o processo sem representar o mercado nacional [0.2, p.13]; cesta nacional de 12–15 só com histórico, insumos e viabilidade fechados [0.2, pp.6, 13].

**Proposta desta síntese (marcada como proposta, para o Léo aprovar/ajustar):**

- **Degrau 0 — papel e código (imediato):** repo com metodologia viva, dicionário de dados e cálculo implementado com os 14 testes passando sobre dados sintéticos. Critério de “funcionando”: qualquer pessoa reproduz o exemplo 1.000 → 1.009,3 e os bloqueios (suspensão, inviabilidade) a partir do repo.
- **Degrau 1 — série de observação (bruta, não-oficial):** 3 produtos com fonte pública frequente e especificação simples (sugestão: banana prata, tomate e cebola, que estão na cesta da 0.1 e têm boletim de Ceasa), 1–2 praças, coleta semanal registrada no cadastro da 0.2 e agregação mensal. Publicação interna/rotulada como observação, com cobertura e divergências expostas. Fontes públicas viáveis a confirmar permissão e formato: boletins de Ceasas estaduais, séries da Conab, indicadores Cepea/Esalq e a própria Agrolink já em mãos — nenhuma entra como “oficial” sem direito de uso confirmado [0.2, p.13].
- **Degrau 2 — Preço de Referência piloto:** recrutar informantes reais (cooperativa, atacadistas, indústria) até atingir os mínimos do método inicial numa célula; rodar em sombra por 3 meses consecutivos. Critério de “funcionando”: 3 fechamentos mensais reproduzidos por segundo revisor, com trilha completa, sensibilidade a um grupo medida e nenhuma correção silenciosa.
- **Degrau 3 — cesta e pontos:** só então montar a cesta 12–15 com pesos trimestrais, limites 15%/25% e data-base em ata, como manda a 0.2 [0.2, pp.6–8, 13]. Açaí entra como célula de observação desde o Degrau 1 se o Léo decidir (pergunta 3), para ir construindo histórico enquanto a cesta oficial não fecha.
- **Frequência:** mensal oficial conforme os textos; a coleta semanal do Degrau 1 já gera a matéria-prima da futura série diária da mesa, sem prometer o que ainda não é referência.

Em uma frase: os textos já têm tese, fórmula e freio; o que falta é **dado primário com dono, praça e prova** — e é isso que o trabalho bruto precisa produzir primeiro.
