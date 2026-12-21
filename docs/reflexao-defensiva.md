# Reflexão sobre Defesa e Mitigação

## 1. Por que entender ameaças de forma defensiva?
Ransomware e keyloggers costumam ser bem-sucedidos não apenas por sofisticação técnica, mas por explorarem **falhas operacionais e humanas** — como credenciais fracas, ausência de backups isolados, excesso de privilégios e falta de visibilidade sobre processos e tráfego de saída.

---

## 2. Camadas de Proteção (Defesa em Profundidade)

### Prevenção
- **Conscientização e Anti-Phishing:** capacitar usuários a reconhecer e-mails, links e anexos suspeitos, principal vetor inicial dessas ameaças.
- **Princípio do Menor Privilégio:** contas de uso diário não devem ter privilégios administrativos nem acesso irrestrito a diretórios críticos.
- **Gestão de Segredos:** evitar armazenar senhas ou tokens em texto claro em arquivos locais; utilizar gerenciadores de senhas ou cofres dedicados.
- **MFA (Autenticação Multifator):** reduz o impacto caso uma credencial seja exposta por captura de entrada.
- **Atualizações Constantes:** manter sistema operacional e aplicativos corrigidos contra falhas conhecidas.

### Detecção e Contenção
- **Antivírus / EDR:** monitorar comportamentos anômalos, como leitura ou modificação acelerada de muitos arquivos e execução persistente de scripts não autorizados.
- **Firewall e Controle de Saída (Egress):** restringir conexões externas inesperadas para dificultar comunicação remota e exfiltração de dados.
- **Sandboxing:** testar arquivos e scripts desconhecidos em ambientes isolados antes de permitir sua execução em produção.

### Recuperação
- **Estratégia de Backup 3-2-1:** três cópias dos dados, em duas mídias diferentes, com ao menos uma cópia offline ou imutável.
- **Testes de Restauração:** backups só são confiáveis quando sua recuperação é validada periodicamente.
- **Plano de Resposta a Incidentes:** definir previamente como isolar equipamentos comprometidos, preservar evidências e comunicar partes interessadas.

---

## 3. Aprendizados do Simulador Seguro
Mesmo um script simples e transparente em Python gera vestígios observáveis no sistema (processo ativo, acesso a arquivos locais e escrita em log). Isso reforça a importância de:
1. Revisar periodicamente permissões de diretórios sensíveis.
2. Não versionar logs locais ou arquivos `.env` reais em repositórios públicos.
3. Priorizar o entendimento de **detecção e mitigação** acima da implementação ofensiva.

## 4. Como o Monitoramento de Integridade Ajuda na Defesa
Um baseline de hashes SHA-256 registra uma referência do conteúdo dos arquivos. Comparações posteriores ajudam a identificar arquivos alterados, novos ou removidos, permitindo investigar mudanças inesperadas mais cedo. O hash aponta uma diferença, mas não determina sozinho se ela é maliciosa; a análise deve considerar a origem e o contexto da alteração.
