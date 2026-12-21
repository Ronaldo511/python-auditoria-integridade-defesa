# Auditoria e Integridade Defensiva com Python

Projeto educacional de cibersegurança desenvolvido para estudar, de forma
defensiva e em laboratório controlado, como funcionam ameaças como
ransomware e keyloggers — e, principalmente, como detectar alterações,
auditar arquivos e se proteger delas.

> ⚠️ **Escopo defensivo:** este repositório não contém ransomware, keylogger
> global, criptografia maliciosa, persistência, ocultação, comunicação de
> rede nem coleta real de credenciais. Todos os dados são fictícios e tudo
> acontece dentro da pasta de laboratório do próprio projeto.

## Como o projeto foi feito

Este projeto foi construído **manualmente por mim, sem uso de modo agente**.
Eu estudei os conceitos nas aulas, planejei a estrutura, escrevi os scripts,
criei os dados fictícios, rodei os testes e publiquei o repositório por conta
própria. A ideia foi aprender fazendo: entender cada linha, cada comando e
cada decisão de segurança em vez de apenas gerar o resultado final.

O caminho que segui foi:

1. **Estudo dos conceitos** — como ransomware sequestra dados por
   criptografia e como keyloggers capturam o que é digitado, e quais
   brechas humanas e técnicas eles exploram.
2. **Desenho do laboratório** — uma pasta isolada, só com dados fictícios,
   para experimentar sem risco para arquivos reais.
3. **Implementação manual dos scripts** — um simulador transparente de
   registro/auditoria e um monitor de integridade baseado em hashes.
4. **Testes** — validação automática do comportamento dos scripts em
   diretórios temporários.
5. **Documentação e publicação** — reflexão defensiva, este README e a
   publicação no GitHub como portfólio técnico.

## Objetivos

- Compreender conceitualmente o funcionamento de ransomware e keyloggers;
- Demonstrar, de forma transparente e consentida, como um registro local de
  eventos pode ser gerado e auditado;
- Detectar alterações em arquivos usando hashes SHA-256 (integridade);
- Praticar testes automatizados com a biblioteca padrão do Python;
- Documentar estratégias de defesa: backup, MFA, menor privilégio,
  antivírus/EDR, sandboxing e conscientização do usuário;
- Usar o GitHub como portfólio técnico de Segurança Defensiva / Blue Team.

## O que o projeto contém

### `simulador_auditoria.py`
Simulador defensivo e transparente. Recebe um texto explícito (pelo
argumento `--texto` ou digitado no próprio terminal), registra esse texto
com data e hora em `registro_simulacao.log` e procura marcadores sintéticos
("token", "senha", "chave") apenas nos arquivos da pasta `dados_ficticios/`,
sem modificar nada, sem rede e sem capturar teclado. A saída pode ser em
texto ou JSON (`--formato json`).

### `monitor_integridade.py`
Monitor de integridade por SHA-256 com dois comandos:
- `baseline` — calcula o hash de cada arquivo de `dados_ficticios/` e grava
  a referência em `baseline_hashes.json`;
- `check` — recalcula os hashes e classifica os arquivos como íntegros,
  modificados, novos ou removidos, rejeitando links simbólicos e caminhos
  inseguros.

É o mesmo princípio usado por ferramentas profissionais de monitoramento de
integridade: se o conteúdo muda, o hash muda — e a alteração é detectada.

### `dados_ficticios/`
Arquivos de laboratório, 100% fictícios, usados como alvo dos scripts:
- `config_exemplo.txt` — configuração de exemplo do laboratório;
- `token_ficticio.env` — chave demonstrativa falsa, para o simulador
  encontrar os marcadores e o monitor acompanhar a integridade.

### `tests/`
Quatro testes automatizados com `unittest` (sem dependências externas),
rodando em diretórios temporários para não alterar os dados do laboratório.

### `docs/`
- `reflexao-defensiva.md` — reflexão sobre ransomware, keyloggers e as
  medidas de prevenção e defesa contra cada um;
- `roadmap-agente-vscode.md` — anotações de estudo e roteiro de organização
  do laboratório.

### `images/`
Pasta reservada para capturas de tela dos testes (opcional).

## Tecnologias utilizadas

| Tecnologia | Uso no projeto |
|---|---|
| Python 3.10+ | Linguagem de todos os scripts |
| `hashlib` (SHA-256) | Hashes de integridade dos arquivos |
| `argparse` | Interface de linha de comando dos scripts |
| `json` | Baseline de hashes e saída estruturada do simulador |
| `pathlib` | Manipulação segura de caminhos |
| `unittest` + `tempfile` | Testes automatizados isolados |
| Git e GitHub | Versionamento e publicação do portfólio |

Não há dependências externas: tudo usa apenas a biblioteca padrão do Python,
por isso não existe `requirements.txt`.

## Estrutura do repositório

```
python-auditoria-integridade-defesa/
├── .gitignore
├── README.md
├── monitor_integridade.py
├── simulador_auditoria.py
├── dados_ficticios/
│   ├── config_exemplo.txt
│   └── token_ficticio.env
├── docs/
│   ├── reflexao-defensiva.md
│   └── roadmap-agente-vscode.md
├── images/
│   └── README.md
└── tests/
    ├── README.md
    └── test_projeto.py
```

Arquivos gerados localmente e ignorados pelo Git: `registro_simulacao.log`
e `dados_ficticios/baseline_hashes.json`.

## Pré-requisitos

- Python 3.10 ou superior
- Git
- VS Code (opcional, para editar e navegar no projeto)

No Windows, a instalação pode ser feita com o Winget:

```powershell
winget install --id Python.Python.3.12 --exact
winget install --id Git.Git --exact
python --version
git --version
```

## Passo a passo para reproduzir

1. Clone o repositório e entre na pasta:

```bash
git clone https://github.com/Ronaldo511/python-auditoria-integridade-defesa.git
cd python-auditoria-integridade-defesa
```

2. Execute o simulador de auditoria (digite um texto fictício quando pedir):

```powershell
python .\simulador_auditoria.py
```

No Linux/macOS, troque `.\` por `./` nos comandos.

3. Execute o simulador com saída em JSON:

```powershell
python .\simulador_auditoria.py --texto "amostra ficticia" --formato json
```

4. Crie a referência de integridade (baseline):

```powershell
python .\monitor_integridade.py baseline
```

5. Confira a integridade dos arquivos:

```powershell
python .\monitor_integridade.py check
```

A saída lista os arquivos íntegros e aponta qualquer arquivo modificado,
novo ou removido em relação ao baseline. Para ver a detecção funcionando,
altere uma palavra em um arquivo fictício e rode o `check` de novo.

6. Rode os testes automatizados:

```powershell
python -m unittest discover -s tests -v
```

O resultado esperado é `OK`, com os quatro testes aprovados.

## Conceitos defensivos documentados

- **Backup 3-2-1** — a defesa principal contra ransomware: 3 cópias, 2
  mídias diferentes, 1 fora do local, com restauração testada;
- **MFA e gerenciador de senhas** — limitam o estrago de uma senha capturada;
- **Menor privilégio** — cada conta e programa só acessa o que precisa;
- **Antivírus/EDR** — detecção por comportamento, não só por assinatura;
- **Firewall e controle de saída** — dificultam o envio de dados roubados;
- **Sandboxing** — testar o que é suspeito em ambiente isolado, como este
  laboratório;
- **Monitoramento por hashes** — detectar alteração antes que ela vire
  incidente;
- **Conscientização** — phishing e pirataria são a porta de entrada mais
  comum dos dois malwares estudados.

A reflexão completa está em `docs/reflexao-defensiva.md`.

## Segurança e higiene

- Nunca versionar logs, baseline, senhas, tokens, certificados ou `.env`
  reais — o `.gitignore` já protege `*.log`, `baseline_hashes.json`,
  `__pycache__/`, `.env`, `*.pem` e `*.key`;
- Manter os experimentos dentro do laboratório, só com dados fictícios;
- Não adicionar rede, captura global de teclado, persistência ou
  criptografia de arquivos reais a este projeto;
- Rodar os testes antes de cada commit e revisar o `git status`.

## Limitações

Hashes detectam alteração, mas não substituem uma solução profissional de
monitoramento de integridade, EDR ou backup. Este projeto não monitora
processos, rede nem teclado, e não deve ser usado com dados reais.

## Checklist de entrega

- [x] README detalhado e autoexplicativo
- [x] Scripts do laboratório defensivo (simulador e monitor de integridade)
- [x] Dados 100% fictícios
- [x] Quatro testes automatizados aprovados
- [x] Reflexão sobre defesa documentada
- [x] `.gitignore` protegendo logs, baseline e segredos
- [x] Repositório público publicado no GitHub
- [ ] Capturas de tela opcionais em `images/`

## Autor

**Ronaldo Silva** — projeto desenvolvido manualmente, como parte dos estudos
do bootcamp Santander - Cibersegurança do Zero à Prática (DIO).
