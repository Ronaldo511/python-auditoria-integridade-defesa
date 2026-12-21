# Auditoria e Integridade Defensiva com Python

Projeto educacional em Python para estudar conceitos defensivos relacionados a **ransomware**, **keyloggers**, integridade de arquivos e auditoria segura em um laboratório totalmente fictício.

Este repositório não contém ransomware, keylogger global, criptografia maliciosa, persistência, ocultação, comunicação com rede ou exfiltração. O simulador registra somente uma entrada digitada conscientemente pelo usuário e examina exclusivamente uma pasta controlada.

## Objetivos

- Entender, em nível conceitual, o impacto de ransomware e keyloggers.
- Executar uma demonstração transparente de registro local.
- Detectar alterações em arquivos por meio de hashes SHA-256.
- Automatizar testes com a biblioteca padrão do Python.
- Servir como projeto de portfólio para estudos de Segurança Defensiva/Blue Team.

## Tecnologias utilizadas

| Tecnologia | Uso neste projeto |
|---|---|
| Python 3.10+ | Implementação dos scripts e dos testes |
| `argparse` | Interface de linha de comando |
| `hashlib` / SHA-256 | Cálculo de hashes para verificar integridade |
| `json` | Estruturação da saída do simulador e armazenamento do baseline |
| `pathlib` | Manipulação segura de caminhos locais |
| `unittest` | Testes unitários sem dependências externas |
| `tempfile` | Isolamento dos testes em diretórios temporários |
| Git e GitHub | Versionamento e publicação do projeto |

Não há dependências externas ou arquivo `requirements.txt`; toda a implementação usa a biblioteca padrão do Python.

## Como o projeto foi construído

### 1. Preparação do laboratório

Na raiz do projeto, foram criados os diretórios `dados_ficticios`, `docs`, `tests` e `images`. Os dados dessa pasta são 100% fictícios e não representam credenciais reais.

### 2. Simulador transparente de auditoria

O arquivo `simulador_auditoria.py` contém:

1. uma função que recebe um texto explícito;
2. um log local com data e hora;
3. uma inspeção limitada à pasta `dados_ficticios`;
4. uma busca por marcadores sintéticos;
5. uma interface de linha de comando com `--texto` e `--formato`.

Ele não modifica os arquivos examinados e não utiliza captura global de teclado.

### 3. Monitoramento de integridade

O arquivo `monitor_integridade.py` foi dividido em operações claras:

1. `baseline`: percorre os arquivos da pasta controlada e calcula SHA-256.
2. Os hashes são armazenados em `dados_ficticios/baseline_hashes.json`.
3. `check`: compara os arquivos atuais com o baseline.
4. O resultado separa arquivos íntegros, modificados, novos e removidos.

Links simbólicos são rejeitados e caminhos do baseline são validados para impedir referências fora da pasta controlada.

### 4. Testes automatizados

Os testes em `tests/test_projeto.py` usam diretórios temporários para validar:

- registro da entrada em um log temporário;
- preservação dos dados de teste;
- detecção de marcadores apenas na pasta fictícia;
- baseline íntegro;
- arquivo modificado;
- arquivo novo;
- arquivo removido;
- rejeição de caminhos inválidos no baseline;
- estrutura da saída JSON.

### 5. Organização da documentação

A reflexão técnica está em `docs/reflexao-defensiva.md`. O histórico de estudo e os prompts utilizados estão em `docs/roadmap-agente-vscode.md`. Capturas opcionais podem ser armazenadas em `images`, desde que não contenham dados pessoais ou segredos.

## Estrutura do repositório

```text
desafio-malware-defensivo/
├── .gitignore
├── README.md
├── monitor_integridade.py
├── simulador_auditoria.py
├── dados_ficticios/
│   ├── config_exemplo.txt
│   ├── token_ficticio.env
│   └── baseline_hashes.json       # Gerado localmente e ignorado pelo Git
├── docs/
│   ├── reflexao-defensiva.md
│   └── roadmap-agente-vscode.md
├── images/
└── tests/
    └── test_projeto.py
```

## Pré-requisitos

Instale:

- Python 3.10 ou superior;
- Git;
- Visual Studio Code, opcional para editar e executar o projeto.

No Windows, o Python pode ser instalado pelo Winget:

```powershell
winget install --id Python.Python.3.12 --exact
```

O Git pode ser instalado por:

```powershell
winget install --id Git.Git --exact
```

Depois da instalação, abra um terminal novo e confirme:

```powershell
python --version
git --version
```

Se o comando `python` não estiver disponível, use `py` no Windows ou o caminho completo do executável instalado.

## Passo a passo para reproduzir o projeto

### 1. Baixar o repositório

```powershell
git clone https://github.com/Ronaldo511/python-auditoria-integridade-defesa.git
cd python-auditoria-integridade-defesa
```

### 2. Abrir no VS Code

```powershell
code .
```

Também é possível abrir a pasta pelo menu **File > Open Folder**.

### 3. Executar o simulador em texto

```powershell
python .\simulador_auditoria.py
```

Digite um texto fictício quando solicitado. O script mostrará os marcadores encontrados em `dados_ficticios` e criará `registro_simulacao.log`, que é ignorado pelo Git.

### 4. Executar o simulador em JSON

```powershell
python .\simulador_auditoria.py --texto "amostra ficticia" --formato json
```

A saída informa:

- o texto fornecido;
- se a pasta fictícia foi encontrada;
- os arquivos fictícios que continham marcadores.

### 5. Criar o baseline de integridade

```powershell
python .\monitor_integridade.py baseline
```

Esse comando cria `dados_ficticios/baseline_hashes.json`.

### 6. Confirmar a integridade

```powershell
python .\monitor_integridade.py check
```

Uma execução sem alterações deverá apresentar os arquivos como:

```text
Integros:
  - config_exemplo.txt
  - token_ficticio.env

Modificados:
  (nenhum)

Novos:
  (nenhum)

Removidos:
  (nenhum)
```

Para testar uma alteração segura, copie ou edite um arquivo fictício, execute `check` e restaure o conteúdo original. Não use dados pessoais ou reais.

### 7. Executar os testes

```powershell
python -m unittest discover -s tests -v
```

Os testes devem terminar com `OK` e quatro testes executados.

## Como alterar o projeto com segurança

1. Leia o aviso ético e mantenha o simulador limitado ao laboratório.
2. Revise os arquivos existentes antes de fazer alterações.
3. Use diretórios temporários nos testes.
4. Não adicione rede, hooks de teclado, persistência ou criptografia real.
5. Execute os testes após cada mudança.
6. Revise `git status` antes de versionar arquivos.

## Comandos úteis

```powershell
# Ver ajuda dos scripts
python .\monitor_integridade.py --help
python .\simulador_auditoria.py --help

# Ver estado do repositório
git status

# Ver arquivos ignorados pelo .gitignore
git status --ignored

# Remover artefatos locais gerados em testes
Remove-Item .\registro_simulacao.log -ErrorAction SilentlyContinue
Remove-Item .\__pycache__ -Recurse -Force -ErrorAction SilentlyContinue
Remove-Item .\tests\__pycache__ -Recurse -Force -ErrorAction SilentlyContinue
```

## Segurança e higiene

Antes de publicar ou compartilhar o projeto:

- não versionar logs locais;
- não versionar `baseline_hashes.json`;
- não incluir tokens, senhas, certificados ou arquivos `.env` reais;
- não registrar caminhos pessoais absolutos;
- não substituir os arquivos fictícios por dados reais;
- não enviar capturas com informações sensíveis;
- revisar o diff e o estado do repositório antes do commit.

Os seguintes padrões já estão protegidos no `.gitignore`:

```text
*.log
baseline_hashes.json
__pycache__/
.env
*.pem
*.key
```

## Conceitos defensivos documentados

- prevenção e conscientização contra phishing;
- princípio do menor privilégio;
- autenticação multifator;
- backups 3-2-1;
- detecção por antivírus e EDR;
- controle de saída de rede;
- sandboxing;
- preservação de evidências;
- monitoramento de integridade por hashes;
- testes de restauração e plano de resposta a incidentes.

Leia a análise completa em [docs/reflexao-defensiva.md](docs/reflexao-defensiva.md).

## Publicação no GitHub

A partir da raiz do projeto:

```powershell
git init
git add .
git status
git commit -m "feat: adiciona laboratório defensivo de auditoria e integridade"
git branch -M main
git remote add origin https://github.com/Ronaldo511/python-auditoria-integridade-defesa.git
git push -u origin main
```

Se o repositório remoto já tiver um README ou outra alteração inicial, use antes:

```powershell
git pull origin main --rebase
git push -u origin main
```

## Limitações

Este projeto demonstra alterações em arquivos por comparação de hashes, mas não substitui uma solução completa de EDR, SIEM ou FIM empresarial. Um hash confirma diferença de conteúdo; ele não identifica sozinho se uma alteração é maliciosa, legítima ou causada por erro operacional.

## Checklist de entrega

- [x] README detalhado e autoexplicativo.
- [x] Simulador seguro com entrada explícita e saída JSON.
- [x] Monitor SHA-256 com baseline e verificação.
- [x] Quatro testes unitários com `unittest`.
- [x] Dados 100% fictícios.
- [x] `.gitignore` para logs, baseline e caches.
- [ ] Capturas de tela opcionais em `images`.
- [ ] Publicação no repositório GitHub público.
