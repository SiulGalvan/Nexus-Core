# NexusCore

Base de compatibilidad para que el firmware **HeadRush Flex Prime 5.2.0 (HG12)** arranque en la **MX5 (HG04)**.
Genera el `Update.img` en tu equipo a partir de **tus** actualizadores oficiales. Este repositorio no contiene firmware ni binarios.

    python -m nexuscore build --flex <Flex Prime 5.2.0 .exe|Update.img> --mx5 <MX5 2.7 .exe|Update.img> --out salida [--modules ../renexus/modules]
    python -m nexuscore check --modules ../renexus/modules

Opcional: `--package-config Config.json --package-background fondo.png [--package-folder FirmwareUpdater]` deja el resultado como una carpeta de actualizador
(`FirmwareUpdater.exe` y `libusb-1.0.dll` del actualizador oficial de la MX5 que aportes, `Update.img`, tu `Config.json` y tu fondo). Sin esas opciones solo se genera `Update.img`.

Sin módulos produce solo la base (núcleo `core-hg04`). El instalador y los módulos viven en **Renexus**.
Versión 0.2.0 (línea base: MX5 B 0.8.1). Historial: `CHANGELOG.md`.

⚠️ No oficial, bajo tu propio riesgo. Ver `docs/ESTADO.md` de Renexus para lo probado y lo no probado, y su `docs/VOLVER_A_2.7.md` para el riesgo conocido al volver al 2.7.

**Licencia:** pendiente de decidir por el autor (sin archivo `LICENSE`, no se concede licencia sobre el código propio). `nexuscore/vendor/` es MIT (TicT4x, mxedit); ver `THIRD_PARTY_LICENSES.md` y `nexuscore/vendor/LICENSE`.

Sin probar en hardware: la base sola (sin módulos) no se ha instalado nunca en una MX5; lo probado es 0.8.1 = base + módulos de Renexus.
