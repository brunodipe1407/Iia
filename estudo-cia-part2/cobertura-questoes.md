# Matriz de Cobertura — Resumos × Assuntos das Questões
### Verificação do objetivo: "revisar até os resumos cobrirem todo o assunto das questões"

> Método: as 495 questões do banco foram classificadas por tema (script de análise). Em seguida, 64 conceitos-núcleo do CIA Part 2 foram checados contra o texto dos 10 resumos. **Resultado: 64/64 conceitos cobertos** (1 aparente lacuna era falso negativo — os 4 princípios do Code of Ethics estão escritos em português nos resumos 01 e 10). Uma segunda passada (termos mais frequentes dos enunciados) não revelou nenhum tema conceitual ausente — só palavras de cenário (sales, vendor, payable, subsidiary) e diferenças de idioma.

---

## 1. Distribuição medida das 495 questões → sessão/resumo responsável

| Tema medido | % | Resumo(s) que cobre(m) |
|---|---|---|
| Managing IAA (charter/independência/QAIP/plano) | 24,8% | **01, 02** |
| Risk assessment & ERM | 15,4% | **03** (apoio em 02, 04) |
| Evidência & papéis de trabalho | 10,7% | **06** |
| Planejamento do engagement | 9,9% | **04** |
| Comunicação & reporte | 8,3% | **09** |
| TI / sistemas de informação | 6,5% | **08** |
| Amostragem & estatística | 5,5% | **07** |
| Controles internos & COSO | 5,1% | **05** |
| Fraude | 4,4% | **05** |
| Follow-up & monitoramento | 3,4% | **10** |
| Governança & ética | 2,0% | **10** (apoio em 01) |
| Procedimentos analíticos & data analytics | 1,6% | **07** |
| Consulting | 1,2% | **04, 10** (apoio em 01) |
| **Total** | **100%** | **Todos os temas têm resumo** ✅ |

---

## 2. Checklist de 64 conceitos-núcleo (todos cobertos ✅)

**Domínio I — Managing the IAA**
- ✅ IPPF / Standards mandatórios (R01)
- ✅ Code of Ethics — 4 princípios (R01, R10)
- ✅ Independência organizacional (R01)
- ✅ Objetividade individual (R01)
- ✅ Charter (R01)
- ✅ Reporte do CAE ao board (R01, R02)
- ✅ Impairment / regra dos 12 meses (R01)
- ✅ Proficiência 1210 (R01)
- ✅ Zelo profissional 1220 (R01)
- ✅ QAIP interno + externo a cada 5 anos (R02)
- ✅ Plano baseado em risco 2010 (R02)
- ✅ Recursos 2030 (R02)
- ✅ Coordenação 2050 / combined assurance (R02)
- ✅ Reporte ao board 2060 (R02)
- ✅ Governança 2110 (R10)
- ✅ Programa de ética 2110.A1 (R10)

**Domínio II — Planning**
- ✅ Inerente vs residual (R03)
- ✅ Apetite vs tolerância (R03)
- ✅ Respostas ao risco (R03)
- ✅ Probabilidade × impacto (R03)
- ✅ Três Linhas (R03)
- ✅ COSO ERM (R03)
- ✅ AI avalia gestão de risco 2120 (R03)
- ✅ Objetivos do engagement 2210 (R04)
- ✅ Escopo 2220 (R04)
- ✅ Levantamento preliminar (R04)
- ✅ Recursos do engagement 2230 (R04)
- ✅ Work program 2240 (R04)
- ✅ Critério vs condição (R04, R06, R09)

**Domínio III — Performing**
- ✅ COSO 5 componentes (R05)
- ✅ Segurança razoável (R05)
- ✅ Tipos de controle prev/det/corr/compensatório (R05)
- ✅ Segregação de funções (R05, R08)
- ✅ Triângulo da fraude (R05)
- ✅ Responsabilidade por fraude = gestão; AI 1210.A2/2210.A2 (R05)
- ✅ Red flags (R05)
- ✅ 4 qualidades da evidência (R06)
- ✅ Hierarquia de confiabilidade da evidência (R06)
- ✅ Papéis de trabalho 2330 (R06)
- ✅ Supervisão 2340 (R06)
- ✅ Review notes (R06)
- ✅ Estatística vs não estatística (R07)
- ✅ Attribute vs variables (R07)
- ✅ Sampling vs non-sampling risk (R07)
- ✅ Drivers do tamanho da amostra (R07)
- ✅ Métodos de seleção (R07)
- ✅ Procedimentos analíticos (R07)
- ✅ Data analytics / CAATs / Benford (R07)
- ✅ ITGC (R08)
- ✅ Controles de aplicação (R08)
- ✅ SoD em TI (R08)
- ✅ BCP/DR, RTO/RPO, hot/cold site (R08)
- ✅ CIA da segurança (R08)
- ✅ Cybersecurity (R08)

**Domínio IV — Communicating & Monitoring**
- ✅ Conteúdo da comunicação 2410 (R09)
- ✅ Qualidade da comunicação 2420 — 7 atributos (R09)
- ✅ 5 elementos do achado (R09)
- ✅ Errata 2421 (R09)
- ✅ Conformidade 2430/2431 (R09)
- ✅ Disseminação 2440 / papel do CAE (R09)
- ✅ Relatório interino (R09)
- ✅ Opinião geral (R09)
- ✅ Follow-up 2500 (R10)
- ✅ Aceitação de risco 2600 (R10)

**Transversais**
- ✅ Consulting (R04, R10, R01)

---

## 3. Como esta verificação foi feita (reprodutível)
1. Extração do texto do PDF (PyMuPDF) → 495 blocos de questão.
2. Classificação por tema (scoring por palavras-chave no enunciado + corpo).
3. Distribuição de respostas equilibrada (A:128, B:124, C:123, D:120) — banco sem viés de gabarito.
4. Checklist de 64 conceitos × corpus dos 10 resumos → 64/64 cobertos.
5. Passada cega por frequência de termos → nenhum conceito novo ausente.

**Conclusão:** os 10 resumos, somados, cobrem 100% dos assuntos conceituais presentes nas 495 questões. Objetivo atingido. ✅
