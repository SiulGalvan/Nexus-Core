# NexusCore v1.0 — Capa de compatibilidad para HeadRush MX5

[English](README.md) | [Português](README.pt-BR.md) | **Español**

**NexusCore v1.0** es un proyecto de código abierto para construir localmente una imagen de compatibilidad que permita ejecutar el firmware **HeadRush Flex Prime 5.2.0 (HG12)** en el hardware **HeadRush MX5 (HG04)**.

> **Aviso.** No es firmware oficial ni independiente de HeadRush. El repositorio no distribuye firmware propietario ni binarios del fabricante. Una imagen construida correctamente no garantiza que todos los subsistemas funcionen.

## Descripción general

| | |
|---|---|
| **Project** | NexusCore |
| **Version** | 1.0 |
| **Target hardware** | HeadRush MX5 (HG04) |
| **Source firmware** | HeadRush Flex Prime 5.2.0 (HG12) |
| **MX5 updater** | Official 2.7 |
| **License** | GNU GPL v3.0 |

## Objetivos

- Proporcionar una base de compatibilidad reproducible.
- Automatizar la construcción de imágenes de actualización.
- Separar el núcleo de los módulos adicionales.
- Facilitar componentes de otros proyectos y el estudio de las diferencias de hardware.
- Documentar la construcción y evitar redistribuir firmware propietario.

## Arquitectura modular

| Componente | Función |
|---|---|
| `core-hg04` | Base de adaptación para la MX5 (HG04). |
| NexusCore | Prepara el entorno y construye la imagen base. |
| Renexus | Proyecto complementario con instalador y módulos adicionales. |

NexusCore es la base de compatibilidad; Renexus aporta el instalador y los módulos complementarios. Ambos pueden evolucionar de forma independiente.

### Áreas de compatibilidad

Inicialización del sistema, reconocimiento del hardware, configuración de dispositivos, audio, entradas y salidas, comunicación interna y ajustes de plataforma.

## Requisitos

- Python y una copia local de NexusCore.
- Actualizador oficial HeadRush Flex Prime 5.2.0.
- Actualizador oficial HeadRush MX5 2.7.
- Módulos de Renexus, solo si se desean incorporar.

Los archivos oficiales deben obtenerse por los canales correspondientes y proporcionarse localmente.

### Entradas admitidas

Ejecutables oficiales `.exe` o imágenes `Update.img`, según los archivos disponibles.

## Construcción de la imagen

Desde el directorio del proyecto, con rutas adaptadas a tus archivos locales:

```bash
python -m nexuscore build --flex "<Flex Prime 5.2.0 .exe|Update.img>" --mx5 "<MX5 2.7 .exe|Update.img>" --out salida
```

### Con módulos

`--modules` indica el directorio de módulos de Renexus. La ruta del ejemplo debe ajustarse a la instalación local.

```bash
python -m nexuscore build --flex "<Flex Prime 5.2.0 .exe|Update.img>" --mx5 "<MX5 2.7 .exe|Update.img>" --out salida --modules ../renexus/modules
```

### Sin módulos

Al omitir `--modules`, solo se construye la base `core-hg04`.

## Verificación de módulos

```bash
python -m nexuscore check --modules ../renexus/modules
```

Una comprobación correcta de los módulos no equivale a validar el funcionamiento del firmware en el hardware real.

## Paquete de actualización

Las opciones de empaquetado permiten preparar una carpeta de actualización; sin ellas, el resultado es únicamente `Update.img`.

### Opciones de empaquetado

| Option | Purpose |
|---|---|
| `--package-config` | Config.json |
| `--package-background` | Background image |
| `--package-folder` | Output package folder name |

```bash
python -m nexuscore build --flex "<Flex Prime 5.2.0 .exe|Update.img>" --mx5 "<MX5 2.7 .exe|Update.img>" --out salida --package-config Config.json --package-background fondo.png --package-folder FirmwareUpdater
```

### Contenido posible

- `FirmwareUpdater.exe`
- `libusb-1.0.dll`
- `Update.img`
- `Config.json`
- Background image supplied by the user

`FirmwareUpdater.exe` y `libusb-1.0.dll` proceden del actualizador oficial de MX5 aportado por el usuario, no del repositorio.

## Estado del proyecto

La versión 1.0 se centra en construir una imagen de compatibilidad. Construcción, arranque, inicialización, audio, interfaces físicas y estabilidad son etapas distintas y no deben considerarse verificadas por el mero hecho de generar `Update.img`. El estado de las pruebas se documenta en Renexus: `docs/ESTADO.md`.

## Licencia

GNU General Public License v3.0.
