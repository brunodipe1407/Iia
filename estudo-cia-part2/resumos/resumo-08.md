# Resumo 08 — Auditoria de TI / Sistemas de Informação
### Sessão 8 · Domínio III (Performing the Engagement)

## 🧠 Mapa mental rápido
Controles de TI = **gerais (ITGC)** + **de aplicação**. Gerais sustentam o ambiente (acesso, mudanças, operações, desenvolvimento); de aplicação garantem **integridade de cada transação** (input/process/output). Sobre isso: **cyber, BCP/DR e governança de TI**.

## ⭐ Premissas mais importantes (decore)
1. **ITGC (General Controls):** **acesso lógico/físico, gestão de mudanças (change management), desenvolvimento de sistemas (SDLC), operações e backup.** Se os gerais falham, **não se pode confiar** nos controles de aplicação.
2. **Application Controls:** **Input** (validação, dígito verificador, edit checks), **Processing** (totais de controle, reconciliação, run-to-run), **Output** (distribuição e revisão). Garantem **completeza, exatidão e validade** dos dados.
3. **Segregação de funções em TI:** separar **desenvolvimento, operações e segurança/dados**. Programador não deve ter acesso a produção.
4. **Logical access controls:** princípio do **menor privilégio** e **need-to-know**; autenticação (algo que você sabe/tem/é); revisão periódica de acessos.
5. **BCP/DR:** **BCP** (continuidade do negócio, amplo) > **DRP** (recuperação de TI). Métricas: **RTO** (tempo aceitável até recuperar) e **RPO** (perda máxima de dados aceitável). Plano deve ser **testado** periodicamente.
6. **Backups:** estratégia (full/incremental/diferencial), **off-site/replicação**, e **teste de restauração** (backup não testado ≠ backup).
7. **CIA da segurança da informação:** **Confidencialidade, Integridade, Disponibilidade.**
8. **Auditor de TI / proficiência (1210.A3):** o auditor precisa de conhecimento suficiente de riscos e controles de TI e técnicas de auditoria baseadas em tecnologia; pode usar especialista quando necessário.

## 📚 Conteúdo essencial

**Por que ITGC primeiro:** controles de aplicação só são confiáveis se o ambiente geral (mudanças, acesso) for confiável. Auditor avalia ITGC antes de confiar em controles automatizados.

**Change management:** mudanças autorizadas, testadas, aprovadas e segregadas (quem desenvolve ≠ quem move para produção). Ambientes separados: desenvolvimento → teste/homologação → produção.

**SDLC (desenvolvimento):** envolvimento do auditor é **consultivo/preventivo** — revisar controles **durante** o desenvolvimento é mais barato que corrigir depois; cuidado para **não comprometer objetividade** (não tomar decisões de gestão/desenho).

**Cybersecurity:** camadas (defense in depth), firewall, IDS/IPS, criptografia, gestão de patches, conscientização. Auditoria avalia governança de cyber, resposta a incidentes e controles de acesso.

**Continuidade (BCP/DR):**
- **BIA (Business Impact Analysis):** identifica processos críticos e define RTO/RPO.
- Estratégias de site alternativo: **hot site** (pronto, caro), **warm site** (parcial), **cold site** (infraestrutura básica, barato, lento).
- Plano **documentado, comunicado e testado**; resultados de teste retroalimentam o plano.

**Dados e privacidade:** controles sobre dados pessoais (LGPD/GDPR), classificação de informação, retenção e descarte seguro.

**End-user computing / planilhas:** risco de erro e falta de controle de versão; cobrado como fraqueza de controle.

## ⚠️ Pegadinhas do tema
- **ITGC vs application controls** — não troque. Acesso/mudança = geral; validação de campo/total de lote = aplicação.
- **Hot vs cold site** — hot = recuperação rápida e cara; cold = barata e lenta.
- **RTO ≠ RPO** — RTO é **tempo** para voltar; RPO é **quanto de dado** se aceita perder.
- **Backup não testado** não conta como controle eficaz.
- **Auditor codificando/decidindo no SDLC** → perde objetividade; o papel é avaliar/aconselhar.
- **Programador com acesso a produção** = falha de SoD em TI (clássico).

## 🎯 Quando em dúvida (regra do tema)
Se o cenário envolve **integridade de uma transação específica** → controle **de aplicação**. Se envolve **ambiente, acesso, mudança, operação** → controle **geral (ITGC)**, e ele é pré-requisito para confiar nos demais.

## ✅ Conceitos-chave para o recall de 15 min
ITGC (acesso/mudança/SDLC/operações) · application (input/process/output) · SoD em TI · menor privilégio · BCP>DRP, RTO/RPO, hot/cold site · CIA · 1210.A3.
