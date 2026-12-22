# NexusCore v1.0 — Compatibility framework for HeadRush MX5

**English** | [Português](README.pt-BR.md) | [Español](README.es.md)

**NexusCore v1.0** is an open-source project for locally building a compatibility image intended to run **HeadRush Flex Prime 5.2.0 (HG12)** firmware on **HeadRush MX5 (HG04)** hardware.

> **Notice.** This is neither official HeadRush firmware nor a standalone firmware distribution. The repository does not redistribute proprietary firmware or manufacturer binaries. A successfully built image does not guarantee that every subsystem works.

## Overview

| | |
|---|---|
| **Project** | NexusCore |
| **Version** | 1.0 |
| **Target hardware** | HeadRush MX5 (HG04) |
| **Source firmware** | HeadRush Flex Prime 5.2.0 (HG12) |
| **MX5 updater** | Official 2.7 |
| **License** | GNU GPL v3.0 |

## Project goals

- Provide a reproducible compatibility base.
- Automate update-image building.
- Keep the core separate from optional modules.
- Facilitate integration of other projects and research into hardware differences.
- Document the build process and avoid redistributing proprietary firmware.

## Modular architecture

| Component | Role |
|---|---|
| `core-hg04` | Adaptation base for MX5 (HG04). |
| NexusCore | Prepares the environment and builds the base image. |
| Renexus | Companion project supplying the installer and additional modules. |

NexusCore provides the compatibility base; Renexus provides the installer and optional modules. The two projects can evolve independently.

### Compatibility areas

System initialization, hardware detection, device configuration, audio, input/output interfaces, internal communication and platform-specific settings.

## Requirements

- Python and a local NexusCore checkout.
- Official HeadRush Flex Prime 5.2.0 updater.
- Official HeadRush MX5 2.7 updater.
- Renexus modules, only if needed.

Obtain official firmware files through the appropriate official channels and provide them locally.

### Supported inputs

Official `.exe` updaters or `Update.img` images, depending on the files available.

## Building the image

Run from the project directory, replacing example paths with your local files:

```bash
python -m nexuscore build --flex "<Flex Prime 5.2.0 .exe|Update.img>" --mx5 "<MX5 2.7 .exe|Update.img>" --out salida
```

### With modules

`--modules` specifies the Renexus module directory. Adjust the example path to your local installation.

```bash
python -m nexuscore build --flex "<Flex Prime 5.2.0 .exe|Update.img>" --mx5 "<MX5 2.7 .exe|Update.img>" --out salida --modules ../renexus/modules
```

### Without modules

Omitting `--modules` builds only the `core-hg04` base.

## Module checks

```bash
python -m nexuscore check --modules ../renexus/modules
```

Passing module checks does not constitute full validation of firmware operation on physical hardware.

## Update package

Packaging options can prepare an update folder; without them, only `Update.img` is generated.

### Packaging options

| Option | Purpose |
|---|---|
| `--package-config` | Config.json |
| `--package-background` | Background image |
| `--package-folder` | Output package folder name |

```bash
python -m nexuscore build --flex "<Flex Prime 5.2.0 .exe|Update.img>" --mx5 "<MX5 2.7 .exe|Update.img>" --out salida --package-config Config.json --package-background fondo.png --package-folder FirmwareUpdater
```

### Possible package contents

- `FirmwareUpdater.exe`
- `libusb-1.0.dll`
- `Update.img`
- `Config.json`
- Background image supplied by the user

`FirmwareUpdater.exe` and `libusb-1.0.dll` come from the official MX5 updater supplied by the user, not from this repository.

## Project status

Version 1.0 focuses on building a compatibility image. Building, booting, hardware initialization, audio, physical interfaces and stability are separate stages; generating `Update.img` does not mean they have been verified. See Renexus `docs/ESTADO.md` for test status.

## License

GNU General Public License v3.0.
