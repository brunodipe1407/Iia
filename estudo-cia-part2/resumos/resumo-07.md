# Resumo 07 — Amostragem, Estatística e Procedimentos Analíticos / Data Analytics
### Sessão 7 · Domínio III (Performing the Engagement)

## 🧠 Mapa mental rápido
Quando não dá para testar 100%, **amostra-se**. **Estatística** = seleção aleatória + projeção com confiança mensurável; **não estatística** = julgamento. **Procedimentos analíticos** comparam o real com uma **expectativa**; **data analytics/CAATs** ampliam para 100% da população.

---

## ⭐ Premissas mais importantes (decore)
1. **Amostragem estatística:** permite **medir/quantificar o risco de amostragem** e **projetar** o resultado para a população com nível de confiança. Exige **seleção aleatória**.
2. **Amostragem não estatística (por julgamento):** pode ser **mais custo-efetiva**, mas **não** permite projeção estatística objetiva. A escolha **afeta os procedimentos de teste e a avaliação**, não a "competência" da evidência por si.
3. **Sampling risk:** risco de a amostra **não representar** a população (conclusão difere do teste de 100%). **Non-sampling risk:** erro humano/procedimento errado (independe do tamanho da amostra).
4. **Attribute sampling** = testa **taxa de desvio/ocorrência** (sim/não, controle funcionou ou não) → usado em **testes de controle**.
5. **Variables sampling** = estima **valor/montante** (R$) → usado em **testes substantivos** (ex.: superavaliação de estoque).
6. **Tamanho da amostra ↑ quando:** ↑ nível de confiança desejado, ↓ erro tolerável (tolerable rate/misstatement), ↑ taxa de desvio esperada, ↑ variabilidade da população. População **grande** quase não muda o tamanho.
7. **Procedimentos analíticos:** úteis no **planejamento** (identificar áreas de risco) e na **execução** (evidência); diferenças significativas do esperado exigem **investigação**.
8. **CAATs / data analytics:** permitem testar **100% da população**, achar anomalias, duplicidades, lacunas de sequência; **Benford** detecta padrões anômalos de dígitos.

---

## 📚 Conteúdo essencial

**Métodos de seleção:**
- **Aleatória simples** (random) — cada item igual chance.
- **Sistemática** (intervalo fixo) — cuidado com padrões cíclicos na população.
- **Estratificada** — divide a população em subgrupos homogêneos (reduz variabilidade, melhora eficiência) — boa quando há itens de valor muito alto.
- **Por blocos/haphazard** — geralmente **inadequadas** para inferência estatística.

**Parâmetros estatísticos (relação com o tamanho da amostra):**
| Parâmetro | Efeito no tamanho |
|---|---|
| ↑ Confiança | ↑ amostra |
| ↑ Erro tolerável | ↓ amostra |
| ↑ Erro esperado | ↑ amostra |
| ↑ Variabilidade (desvio-padrão) | ↑ amostra |

**Procedimentos analíticos — exemplos:** análise de tendência (year-over-year), análise de razões (ratio), comparação com orçamento/setor, análise de regressão, razoabilidade. Q1 do banco: para avaliar **razoabilidade de despesas mensais**, use **trending year-over-year** (não comparar a outros departamentos com atividades diferentes).

**Quando usar analytics no engagement:** planejamento (foco), teste (evidência corroborativa), revisão final (consistência geral).

**Data analytics — capacidades:** população inteira, monitoramento contínuo (continuous auditing), detecção de exceções, matching de bases (ex.: folha × RH), análise de duplicidades e gaps. Requer dados de **qualidade** e entendimento da fonte.

---

## ⚠️ Pegadinhas do tema
- **"Estatística dá evidência mais competente que não estatística"** = FALSO. A diferença é a **capacidade de projetar/medir risco**, não a competência da evidência (Q2 do banco: resposta certa = "a decisão afeta os procedimentos de teste").
- **Attribute (controle/taxa) vs Variables (valor/R$)** — não troque.
- **População grande → amostra muito maior?** Não significativamente. O que manda é confiança, erro tolerável, erro esperado e variabilidade.
- **Sampling risk vs non-sampling risk** — aumentar a amostra reduz o **sampling**, não o **non-sampling** (erro de execução).
- **Variação analítica = explicada?** Só após **investigar**. Não aceite explicação não corroborada.

---

## 🎯 Quando em dúvida (regra do tema)
Teste de **controle** → pense **attribute**. Teste de **valor monetário** → pense **variables**. Se a questão pede "quando a amostra aumenta", lembre: **mais confiança e menos erro tolerável = amostra maior**. Diferença analítica inesperada → **investigar**.

## ✅ Conceitos-chave para o recall de 15 min
Estatística projeta/mede risco · não estatística = julgamento (pode ser mais barata) · attribute vs variables · drivers do tamanho da amostra · sampling vs non-sampling risk · analytics testa 100% · variação → investigar.
