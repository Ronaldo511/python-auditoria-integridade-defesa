# 🗺️ Roadmap Completo — Concluindo o Projeto no Modo Agente do VS Code

Este guia passo a passo organiza todas as etapas para finalizar, evoluir, testar e publicar o projeto [desafio-malware-defensivo](../README.md) usando o **Modo Agente** no VS Code (ex.: GitHub Copilot Chat em modo *Agent*).

> **Escopo deste roadmap:** todas as etapas e prompts abaixo são voltados exclusivamente à **simulação segura em terminal**, **monitoramento de integridade defensivo**, **testes automatizados**, **documentação de portfólio** e **publicação no GitHub** — sem código de ransomware, keylogger global, furtividade ou exfiltração de dados.

---

## Visão Geral das Fases

```text
Fase 1: Preparar ambiente (Python, Git, VS Code Agent)
   ↓
Fase 2: Validar e executar o simulador base
   ↓
Fase 3: Evoluir o projeto (FIM defensivo, relatório JSON e testes)
   ↓
Fase 4: Revisar documentação e organizar evidências (/images)
   ↓
Fase 5: Qualidade, segurança e higiene do repositório
   ↓
Fase 6: Publicar no GitHub e concluir entrega da DIO
```

---

## Fase 1 — Preparar o Ambiente e o Modo Agente

### Passo 1.1 — Pré-requisitos na máquina
- [ ] **Python 3.10+** instalado (marque *"Add python.exe to PATH"* no instalador ou rode `winget install Python.Python.3.12`).
- [ ] **Git** instalado (`winget install Git.Git`, se ainda não estiver presente).
- [ ] **VS Code** atualizado com as extensões:
  - **Python** (Microsoft)
  - **GitHub Copilot** e **GitHub Copilot Chat** (ou outra extensão com modo agente configurada)

### Passo 1.2 — Abrir a pasta correta
1. No VS Code: **File > Open Folder...** (`Ctrl+K`, `Ctrl+O`).
2. Selecione a pasta:
   `desafio-malware-defensivo`
3. Abra o Chat (`Ctrl+Alt+I` ou ícone lateral) e selecione o modo **Agent**.

### Passo 1.3 — Prompt de diagnóstico inicial
Cole no Modo Agente:

```text
Verifique meu ambiente para este projeto:
1. Confirme a versão do Python e do Git no terminal.
2. Liste a estrutura de arquivos atual da pasta aberta.
3. Confirme se o interpretador Python está selecionado corretamente.
4. Não altere nenhum arquivo ainda; apenas me informe se algo estiver faltando e como corrigir.
```

**Critério de conclusão:** `python --version` e `git --version` funcionando no terminal integrado, e lista de arquivos exibida sem erros.

---

## Fase 2 — Executar e Validar o Projeto Base

### Passo 2.1 — Rodar o simulador seguro
Cole no Modo Agente:

```text
Execute o script `simulador_auditoria.py` usando um texto fictício de teste via entrada padrão,
mostre o conteúdo gerado em `registro_simulacao.log` e confirme que `dados_ficticios/` não foi modificado.
Ao final, confirme que o `.gitignore` está ignorando `*.log`.
```

### Passo 2.2 — Validar manualmente (recomendado)
Rode você mesmo no terminal para gerar o print de evidência:
```powershell
python simulador_auditoria.py
```

**Critério de conclusão:** `registro_simulacao.log` gerado com timestamp, entrada do prompt e marcadores sintéticos encontrados apenas em `dados_ficticios/`.

---

## Fase 3 — Evoluir o Projeto com Recursos Defensivos (Diferencial de Portfólio)

Aqui você transforma o projeto básico em um portfólio técnico completo de **Blue Team** usando o Modo Agente em ciclos curtos (um prompt por vez, revisando o diff antes de aceitar).

### Passo 3.1 — Adicionar verificação de integridade (File Integrity Monitoring simples)
Um ótimo contraponto defensivo ao conceito de ransomware é calcular e comparar hashes SHA-256 de uma pasta controlada para detectar alterações inesperadas.

Prompt para o Modo Agente:
```text
Crie um módulo defensivo chamado `monitor_integridade.py` (apenas biblioteca padrão do Python: pathlib, hashlib, json, argparse) que opere exclusivamente dentro de `dados_ficticios/`:
- Subcomando `baseline`: calcula o hash SHA-256 de cada arquivo em `dados_ficticios/` e salva em `baseline_hashes.json`.
- Subcomando `check`: compara os arquivos atuais com `baseline_hashes.json` e reporta arquivos íntegros, modificados, novos ou removidos.
- Restrinja os caminhos para não sair da pasta `dados_ficticios/`.
- Adicione docstrings claras e mensagens legíveis em português.
```

### Passo 3.2 — Melhorar o `simulador_auditoria.py` com saída estruturada e argumentos
Prompt para o Modo Agente:
```text
Refatore `simulador_auditoria.py` mantendo exatamente o mesmo escopo seguro (sem hooks globais, sem rede e sem modificar `dados_ficticios/`):
- Adicione suporte opcional a `--texto` (para facilitar testes automatizados) e `--formato` (`texto` ou `json`).
- Use `argparse` e funções pequenas e bem tipadas.
- Garanta que `registro_simulacao.log` continue sendo criado apenas localmente e ignorado pelo `.gitignore`.
- Atualize o `.gitignore` se necessário para ignorar `baseline_hashes.json` ou relatórios temporários gerados em teste.
```

### Passo 3.3 — Criar testes automatizados (`unittest`)
Prompt para o Modo Agente:
```text
Crie `tests/test_projeto.py` usando apenas `unittest` e `tempfile` da biblioteca padrão para testar:
1. `simulador_auditoria.py`: registro de entrada em log temporário e detecção de marcadores apenas em arquivos fictícios.
2. `monitor_integridade.py`: geração de baseline, detecção de arquivo íntegro, alterado, novo e removido em pasta temporária.
3. Execute `python -m unittest discover -s tests -v` e corrija qualquer falha encontrada.
```

**Critério de conclusão:** todos os testes unitários passando e nenhum arquivo em `dados_ficticios/` alterado durante os testes.

---

## Fase 4 — Documentação, Reflexão e Evidências Visuais

### Passo 4.1 — Organizar capturas de tela em `/images`
1. Crie a pasta `images/`.
2. Salve capturas limpas (sem usuário real sensível, sem tokens, sem dados pessoais):
   - `images/execucao-simulador.png` — saída do `simulador_auditoria.py`.
   - `images/monitor-integridade.png` — saída do `monitor_integridade.py check`.
   - `images/testes-unitarios.png` — saída do `unittest`.

### Passo 4.2 — Revisar e expandir `docs/reflexao-defensiva.md`
Prompt para o Modo Agente:
```text
Revise `docs/reflexao-defensiva.md` e adicione uma seção curta chamada
"Como o Monitoramento de Integridade Ajuda na Defesa" conectando o uso de hashes SHA-256
ao conceito de detecção precoce de alterações indevidas em arquivos.
Mantenha o texto conciso, em português claro e focado exclusivamente em boas práticas defensivas.
```

### Passo 4.3 — Atualizar o `README.md` principal
Prompt para o Modo Agente:
```text
Atualize o `README.md` para refletir a versão final do projeto:
- Atualize a árvore de diretórios com `monitor_integridade.py`, `tests/` e `images/` (se houver imagens).
- Adicione comandos de uso de `simulador_auditoria.py`, `monitor_integridade.py` e dos testes unitários.
- Adicione links relativos corretos para as imagens que realmente existirem em `images/`.
- Revise a ortografia e o Markdown para ficar limpo no GitHub.
```

**Critério de conclusão:** `README.md` revisado com pré-visualização (`Ctrl+Shift+V`) sem links quebrados.

---

## Fase 5 — Higiene, Segurança e Qualidade Antes do Push

### Passo 5.1 — Adicionar licença (opcional, boa prática) e CI básico (opcional)
Prompt para o Modo Agente:
```text
Verifique se o repositório está pronto para ser público no GitHub:
1. Adicione um arquivo `LICENSE` com licença MIT (usando placeholder `[SEU NOME]` e ano atual).
2. Opcionalmente, crie `.github/workflows/tests.yml` para rodar `python -m unittest discover -s tests -v` em pushes e pull requests.
3. Confirme se `requirements.txt` é desnecessário (já que o projeto usa apenas biblioteca padrão) e mencione isso no `README.md`.
```

### Passo 5.2 — Auditoria final antes de versionar
Prompt para o Modo Agente:
```text
Faça uma revisão final de segurança e higiene antes do commit:
1. Verifique se não há arquivos `.log`, `__pycache__/`, credenciais reais, caminhos pessoais absolutos ou dados sensíveis no repositório.
2. Rode `python -m unittest discover -s tests -v` uma última vez.
3. Liste exatamente quais arquivos serão incluídos no commit inicial (usando `git status`).
4. Decida comigo se devo manter ou remover `docs/roadmap-agente-vscode.md` antes de publicar.
```

**Critério de conclusão:** árvore limpa, testes verdes, nenhum log ou segredo pronto para ser enviado.

---

## Fase 6 — Publicar no GitHub e Concluir o Desafio

### Passo 6.1 — Criar o repositório público no GitHub
1. Acesse [github.com/new](https://github.com/new).
2. Defina o nome (ex.: `dio-estudo-defensivo-ransomware-keylogger`).
3. Marque **Public**.
4. **Não** inicialize com README/gitignore (o projeto já tem os seus).

### Passo 6.2 — Inicializar Git e enviar
Pelo terminal integrado do VS Code (ou pedindo ao agente para executar cada comando com sua confirmação):

```powershell
git init
git add .
git status
git commit -m "feat: projeto defensivo sobre ransomware, keyloggers e integridade de arquivos"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git
git push -u origin main
```

### Passo 6.3 — Checklist final de entrega
- [ ] Repositório público acessível no GitHub.
- [ ] `README.md` renderizando corretamente com links e (se houver) imagens funcionando.
- [ ] Aba **Actions** verde (se tiver adicionado o workflow de testes).
- [ ] Nenhum arquivo `.log`, `.env` real ou dado pessoal no histórico de commits.
- [ ] Link do repositório enviado na plataforma do desafio.

---

## Boas Práticas ao Usar o Modo Agente no VS Code

1. **Um passo pequeno por prompt:** evita mudanças grandes difíceis de revisar.
2. **Sempre revise o diff** antes de clicar em *Keep / Accept* nas alterações propostas.
3. **Peça para rodar testes** após cada mudança de código.
4. **Nunca autorize o agente a expor dados reais** (tokens, senhas, logs pessoais) ou rodar `git push` antes de conferir `git status`.
5. **Mantenha o foco defensivo:** se o agente sugerir algo fora do escopo seguro do laboratório, peça para reverter e seguir apenas a especificação deste roadmap.
