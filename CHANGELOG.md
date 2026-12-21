# Changelog

## 0.2.0
- Salida opcional como carpeta de actualizador (`--package-config`, `--package-background`, `--package-folder`): copia `FirmwareUpdater.exe` y `libusb-1.0.dll` del actualizador oficial de la MX5 aportado, el `Update.img` nuevo, el `Config.json` y el fondo elegidos. Valida que el Config sea JSON con clave `config` y que el fondo sea PNG.
- La carpeta de trabajo (actualizador extraído) se borra al terminar.
- Se elimina `docs/CONTRATO.md`; se añade `THIRD_PARTY_LICENSES.md`.

## 0.1.0 — línea base (MX5 B 0.8.1)
- Motor: contenedor AZ0x, edición de dtb, parches en ext4 (archivos, enlaces, inserciones con ancla, bytes en el sitio), FIT.
- Módulo del núcleo `core-hg04`: dtb de HG04 derivado del de HG12, `dtbo` y `boot.scr` de la MX5 2.7, `az01-data-mkfs` seguro.
- Detección de choques entre módulos (declarada y en construcción). `python -m nexuscore build|check`. API 1.
- Verificado: con los módulos de Renexus reproduce el 0.8.1 en contenido (ver su `docs/ESTADO.md`). Sin probar en hardware: la imagen reconstruida y la base sola.
