# Índice AKIN — Motor de cálculo em código (v0)

Implementação local preparada em 27/12/2026, a pedido do Léo: “Constrói o
motor de cálculo do Índice em código”. Traduz para Python (só biblioteca
padrão) o desenho de [`motor-de-calculo.md`](motor-de-calculo.md) com as
correções aceitas da crítica: hierarquia de suficiência A–E, três
referências (integral, parcial, contratual), dispersão ≠ volatilidade e
pesos 70/20/5/5 como hipótese em competição, não como dogma.

**Nenhum preço oficial é declarado por este código.** A saída é série de
observação rotulada por nível de evidência, com suspensão honesta quando a
evidência não basta. Dado real vem da captação; oficial exige governança,
segundo revisor humano e decisão expressa.

## Como rodar

```bash
python3 scripts/validar_cadastro.py   # cadastro-mestre dos 92 produtos
python3 scripts/validar_pracas.py     # registro de praças v0 (48 praças, 27 UFs)
python3 scripts/simular_motor.py      # cenários sintéticos rotulados SIMULAÇÃO
python3 -m unittest discover -s tests -v
```

## O que foi implementado

| Módulo | Responsabilidade |
|---|---|
| `src/indice/observacao.py` | Observação imutável (frozen) com hash SHA-256 encadeado; correção é versão nova ligada à anterior; intenção futura em bloco separado, fora do preço; clima como covariável |
| `src/indice/validacao.py` | Rejeição motivada e retenção do rejeitado (produto/praça fora do cadastro, preço não positivo, sem grupo, fonte pública sem permissão, data futura, duplicata, hash inválido) |
| `src/indice/normalizacao.py` | Unidade canônica só com fator do registro (tonelada→kg, dúzia→unidade…) ou fator de embalagem documentado com prova (caixa de 20 kg); sem fator/prova, não normaliza e fica retido contável |
| `src/indice/celula.py` | Um voto por grupo independente pela evidência mais forte; medianas por estrato combinadas com pesos configuráveis (padrão 70/20/5/5, rotulado hipótese); extremos retidos por MAD/desvio; nível A–E com uso permitido; suspensão com preço `None` (nunca zero, nunca repetido); dispersão IQR/MAD com amostra; volatilidade temporal separada, `None` sem histórico; spread só com os dois lados válidos; estimadores em sombra |
| `src/indice/agregacao.py` | Agregado por mediana de células com cobertura declarada; tetos 15% alimento / 25% região por redistribuição iterativa com inviabilidade declarada; índice em pontos base 1.000 nas referências integral (100% do peso ou suspende) e parcial (cobertura mínima declarada, ausentes divulgados); referência contratual com cascata de contingência escrita |
| `src/indice/publicacao.py` | JSON com metadados obrigatórios: nível, amostra, grupos por estrato, pesos efetivos, dispersão, janela, cobertura, rótulo observação, hash do cálculo, versões |
| `src/indice/auditoria.py` | Hash do cálculo sobre ids das observações + parâmetros + versões: mesmo input, mesmo hash |
| `src/indice/parametros.py` | Parâmetros versionados fora da lógica: pesos, mínimos A–E, cobertura parcial, tetos, base |
| `data/pracas.json` | Registro de praças v0: 48 praças nas 27 UFs (capitais + polos agro regionais justificados), tipos de fonte por elo E1–E5, schema e validador |

### Hierarquia de suficiência A–E (mínimos v0, a calibrar)

| Nível | Critério inicial | Uso permitido |
|---|---|---|
| A | N ≥ 5 grupos e total ≥ 8 | candidato a liquidação financeira |
| B | N ≥ 3, O ≥ 3 e total ≥ 8 | referência comercial |
| C | O ≥ 3, F ≥ 2 e total ≥ 6 | referência indicativa |
| D | total ≥ 3 | inteligência de mercado |
| E | abaixo disso | suspensão |

Abundância de evidência forte dispensa evidência fraca: célula só com
transações provadas suficientes atinge A sem suspender por falta de
declarado — a renormalização de pesos entre estratos presentes acontece
dentro da regra do nível, com pesos efetivos publicados.

### Cenários da simulação (dados sintéticos, valores ilustrativos)

- Célula forte de açaí em Belém (E1): nível A, preço simulado
  R$ 18,3075/kg, dispersão IQR 0,3750.
- Célula com 2 declarados: nível E, suspensa com motivo, preço `None`.
- Inundação com 100 declarados a R$ 60: preço move de R$ 18,3075 para
  R$ 20,3875 — só o peso de 5% do estrato D sobre o salto da mediana dele.
- Spread varejo−produtor simulado de R$ 7,00/kg; com um lado suspenso, o
  spread suspende com motivo próprio.
- Índice com 90% de cobertura: integral suspende; parcial publica
  1.020,00 pontos declarando a célula ausente.

## Decisões e limites desta v0

- **Pesos e mínimos são hipótese/ponto de partida.** Calibração exige dado
  real da captação e competição fora da amostra contra negócios provados
  reservados. Os estimadores desafiantes (mediana ponderada, média
  aparada) já calculam em sombra; nenhum vencedor é declarado sem dado.
- **Praças são estrutura, não fato validado.** Capitais e polos estão
  justificados no registro, mas existência de CEASA/atacado/cooperativa,
  calendário e fuso de cada praça precisam de validação do Léo e da rede
  real antes de a célula ser publicável. Nenhum dado de preço foi inventado.
- **Especificação ainda é slug + qualidade em texto.** O cadastro formal de
  especificações (variedade, classe, calibre, embalagem, peso comprovado)
  continua lacuna conhecida do desenho.
- **Sem persistência, rede ou relógio no cálculo.** Entrada e tempo entram
  como parâmetros; a reprodução é exata. Banco, API pública e coleta são
  frentes seguintes.
- **Segundo revisor é humano.** O hash reproduzível prepara a assinatura;
  não a substitui.
- Extremo retido pode remover voto honesto quando um estrato é inundado
  (mediana deslocada); a retenção é registrada e contável, e a revisão
  documental decide — comportamento a observar na calibração.

## O que falta

1. Dado real da captação diária (chatbot com informante verificado) entrando
   pela mesma porta: observação imutável, grupo independente, evidência.
2. Calibração de pesos 70/20/5/5 e mínimos A–E por produto/mercado, com
   competição de estimadores fora da amostra.
3. Cadastro de especificações e validação das praças com a rede real.
4. Persistência, janela diária com corte por praça, publicação/API e
   boletim — sempre com nível, amostra e cobertura.
5. Governança do oficial: segundo revisor, ata de liberação, separação
   AKIN mede / AgroDeri negocia operando.

## Perguntas para o Léo

1. Os mínimos A–E iniciais estão no espírito certo, ou algum nível deve ser
   mais duro/mole antes do dado real chegar?
2. Quais praças do registro v0 são de relação real tua (onde já conheces
   gente) e quais polos devem sair ou entrar?
3. A referência principal continua o atacado E3, com E1 produtor como série
   irmã estratégica — ou a porteira vira a âncora?
4. Cobertura mínima da referência parcial em 80% do peso está bem como
   ponto de partida?
