# NexusCore v1.0 — Camada de compatibilidade para HeadRush MX5

[English](README.md) | **Português** | [Español](README.es.md)

**NexusCore v1.0** é um projeto de código aberto para gerar localmente uma imagem de compatibilidade destinada a executar o firmware **HeadRush Flex Prime 5.2.0 (HG12)** no hardware **HeadRush MX5 (HG04)**.

> **Aviso.** Não é firmware oficial nem uma distribuição independente da HeadRush. O repositório não redistribui firmware proprietário nem binários do fabricante. Uma imagem gerada com sucesso não garante o funcionamento de todos os subsistemas.

## Visão geral

| | |
|---|---|
| **Project** | NexusCore |
| **Version** | 1.0 |
| **Target hardware** | HeadRush MX5 (HG04) |
| **Source firmware** | HeadRush Flex Prime 5.2.0 (HG12) |
| **MX5 updater** | Official 2.7 |
| **License** | GNU GPL v3.0 |

## Objetivos do projeto

- Fornecer uma base de compatibilidade reproduzível.
- Automatizar a construção de imagens de atualização.
- Separar o núcleo dos módulos opcionais.
- Facilitar a integração de outros projetos e a pesquisa de diferenças de hardware.
- Documentar a construção e evitar redistribuir firmware proprietário.

## Arquitetura modular

| Componente | Função |
|---|---|
| `core-hg04` | Base de adaptação para MX5 (HG04). |
| NexusCore | Prepara o ambiente e constrói a imagem base. |
| Renexus | Projeto complementar com instalador e módulos adicionais. |

NexusCore fornece a base de compatibilidade; Renexus fornece o instalador e os módulos opcionais. Os projetos podem evoluir de forma independente.

### Áreas de compatibilidade

Inicialização do sistema, reconhecimento de hardware, configuração de dispositivos, áudio, interfaces de entrada e saída, comunicação interna e ajustes específicos da plataforma.

## Requisitos

- Python e uma cópia local do NexusCore.
- Atualizador oficial HeadRush Flex Prime 5.2.0.
- Atualizador oficial HeadRush MX5 2.7.
- Módulos Renexus, apenas quando necessários.

Obtenha os arquivos oficiais pelos canais correspondentes e forneça-os localmente.

### Entradas aceitas

Atualizadores oficiais `.exe` ou imagens `Update.img`, conforme os arquivos disponíveis.

## Construção da imagem

Execute a partir do diretório do projeto, substituindo os caminhos de exemplo pelos arquivos locais:

```bash
python -m nexuscore build --flex "<Flex Prime 5.2.0 .exe|Update.img>" --mx5 "<MX5 2.7 .exe|Update.img>" --out salida
```

### Com módulos

`--modules` especifica o diretório de módulos do Renexus. Ajuste o caminho de exemplo à instalação local.

```bash
python -m nexuscore build --flex "<Flex Prime 5.2.0 .exe|Update.img>" --mx5 "<MX5 2.7 .exe|Update.img>" --out salida --modules ../renexus/modules
```

### Sem módulos

Sem `--modules`, apenas a base `core-hg04` é construída.

## Verificação de módulos

```bash
python -m nexuscore check --modules ../renexus/modules
```

A aprovação nas verificações de módulos não equivale à validação completa do firmware no hardware real.

## Pacote de atualização

As opções de empacotamento permitem preparar uma pasta de atualização; sem elas, apenas `Update.img` é gerado.

### Opções de empacotamento

| Option | Purpose |
|---|---|
| `--package-config` | Config.json |
| `--package-background` | Background image |
| `--package-folder` | Output package folder name |

```bash
python -m nexuscore build --flex "<Flex Prime 5.2.0 .exe|Update.img>" --mx5 "<MX5 2.7 .exe|Update.img>" --out salida --package-config Config.json --package-background fondo.png --package-folder FirmwareUpdater
```

### Possível conteúdo do pacote

- `FirmwareUpdater.exe`
- `libusb-1.0.dll`
- `Update.img`
- `Config.json`
- Background image supplied by the user

`FirmwareUpdater.exe` e `libusb-1.0.dll` vêm do atualizador oficial da MX5 fornecido pelo usuário, não do repositório.

## Estado do projeto

A versão 1.0 concentra-se na geração de uma imagem de compatibilidade. Construção, inicialização, reconhecimento do hardware, áudio, interfaces físicas e estabilidade são etapas distintas; gerar `Update.img` não significa que todas tenham sido verificadas. Consulte `docs/ESTADO.md` no Renexus para o estado dos testes.

## Licença

GNU General Public License v3.0.
