# NexusCore

### Compatibility Framework for HeadRush MX5

**Versión actual:** 1.0  
**Licencia:** GNU General Public License v3.0

---

## 1. Descripción general

NexusCore es un proyecto de código abierto orientado al
desarrollo de una capa de compatibilidad que permita ejecutar
el firmware HeadRush Flex Prime 5.2.0 (HG12) sobre el
hardware de la HeadRush MX5 (HG04).

El proyecto busca superar las diferencias existentes entre
ambas plataformas mediante la adaptación de componentes
del sistema, configuraciones y mecanismos de inicialización.

NexusCore no constituye un firmware independiente ni una
distribución oficial de HeadRush. Su función principal es proporcionar la infraestructura
necesaria para construir una imagen de actualización
adaptada al hardware de destino.

La generación de esta imagen se realiza localmente,
utilizando archivos de firmware oficiales proporcionados
por el propio usuario por lo que el repositorio no distribuye firmware propietario,
imágenes de actualización originales ni binarios
pertenecientes al fabricante.

---

## 2. Objetivos del proyecto

NexusCore tiene como objetivo principal establecer una
base técnica que permita investigar, desarrollar y mantener
la compatibilidad entre diferentes plataformas HeadRush.

Sus objetivos incluyen:

- Proporcionar una base de compatibilidad reproducible.
- Automatizar la construcción de imágenes de actualización.
- Separar las modificaciones del núcleo de los módulos
  adicionales.
- Facilitar la integración de componentes desarrollados
  por otros proyectos.
- Permitir la investigación de las diferencias entre
  plataformas de hardware.
- Mantener un proceso de construcción documentado.
- Evitar la redistribución de firmware propietario.

El proyecto está diseñado para evolucionar mediante
actualizaciones de su núcleo y componentes de compatibilidad.

---

## 3. Arquitectura del proyecto

NexusCore utiliza una arquitectura modular que separa
la construcción de la imagen de firmware de las
modificaciones adicionales.

### 3.1 NexusCore

NexusCore constituye la base del sistema.

Es responsable de preparar el entorno de construcción
y aplicar las adaptaciones correspondientes al núcleo
de compatibilidad.

El componente principal de esta arquitectura es:

`core-hg04`

Este núcleo representa la base de adaptación destinada
al hardware HeadRush MX5.

### 3.2 Renexus

Renexus es el proyecto complementario encargado de
proporcionar el instalador y los módulos adicionales.

La separación entre ambos proyectos permite mantener
independientes:

- La construcción de la imagen base.
- Los componentes adicionales de compatibilidad.
- Los mecanismos de instalación.
- Las modificaciones específicas de cada módulo.

NexusCore puede utilizarse sin los módulos de Renexus.

En ese caso, únicamente se genera la imagen correspondiente
a la base de compatibilidad.

### 3.3 Integración modular

Cuando se proporciona un directorio de módulos,
NexusCore puede incorporarlos durante el proceso
de construcción.

Esto permite extender la imagen generada sin integrar
permanentemente todos los componentes adicionales
en el núcleo principal.

---

### Consideraciones de compatibilidad

La compatibilidad entre plataformas requiere adaptar
componentes diseñados originalmente para configuraciones
de hardware diferentes.

Entre las áreas que pueden requerir adaptación se encuentran:

- Inicialización del sistema.
- Reconocimiento del hardware.
- Configuración de dispositivos.
- Subsistema de audio.
- Interfaces de entrada y salida.
- Comunicación con componentes internos.
- Configuraciones específicas de plataforma.

La existencia de una imagen construida correctamente
no garantiza que todos los subsistemas funcionen
de manera equivalente al dispositivo original.

El estado de las funciones verificadas y las
limitaciones conocidas debe consultarse en la
documentación técnica de Renexus.

---

## 5. Requisitos

Para utilizar NexusCore es necesario disponer de:

- Python.
- Una copia local del repositorio NexusCore.
- El actualizador oficial HeadRush Flex Prime 5.2.0.
- El actualizador oficial HeadRush MX5 2.7.
- Los módulos de Renexus, cuando se requieran.

Los archivos de firmware deben obtenerse mediante
los canales oficiales correspondientes.

NexusCore no proporciona dichos archivos.

### Formatos de entrada

El sistema admite como entrada los archivos de
actualización indicados en su interfaz de construcción:

- Ejecutables oficiales `.exe`.
- Imágenes `Update.img`.

La disponibilidad de cada formato depende de los
archivos proporcionados por el usuario.

---

## 6. Construcción de la imagen

NexusCore incorpora una interfaz de línea de comandos
para generar una imagen adaptada.

### 6.1 Construcción básica

Desde el directorio del proyecto:

    python -m nexuscore build --flex <Flex Prime 5.2.0 .exe|Update.img> --mx5 <MX5 2.7 .exe|Update.img> --out salida

Este comando utiliza los archivos oficiales
proporcionados por el usuario para generar
la imagen de actualización.

### 6.2 Construcción con módulos

Para incorporar módulos adicionales de Renexus:

    python -m nexuscore build --flex <Flex Prime 5.2.0 .exe|Update.img> --mx5 <MX5 2.7 .exe|Update.img> --out salida --modules ../renexus/modules

El parámetro:

`--modules`

Permite especificar el directorio que contiene
los módulos adicionales.

La ruta utilizada es un ejemplo y debe adaptarse
a la ubicación real de Renexus.

### 6.3 Construcción sin módulos

Si no se proporciona el parámetro `--modules`,
NexusCore genera únicamente la base de compatibilidad.

Esto permite trabajar sobre el núcleo `core-hg04`
sin incorporar componentes adicionales.

---

## 7. Verificación de módulos

NexusCore proporciona un comando para comprobar
los módulos disponibles.

Ejemplo:

    python -m nexuscore check --modules ../renexus/modules

Este comando permite ejecutar las comprobaciones
implementadas por NexusCore sobre el directorio
de módulos indicado.

La superación de estas comprobaciones no debe
interpretarse como una validación completa del
funcionamiento del firmware en el hardware real.

---

## 8. Generación de paquetes de actualización

Además de generar directamente `Update.img`,
NexusCore permite preparar una carpeta de actualización.

Esta funcionalidad utiliza parámetros adicionales.

### Parámetros disponibles

`--package-config`

Especifica el archivo de configuración que se
incorporará al paquete.

`--package-background`

Especifica la imagen de fondo utilizada por
el paquete de actualización.

`--package-folder`

Permite establecer el nombre de la carpeta
del paquete generado.

### Ejemplo

    python -m nexuscore build --flex <Flex Prime 5.2.0 .exe|Update.img> --mx5 <MX5 2.7 .exe|Update.img> --out salida --package-config Config.json --package-background fondo.png --package-folder FirmwareUpdater

### Contenido del paquete

Cuando se utilizan las opciones correspondientes,
el paquete puede contener:

- FirmwareUpdater.exe
- libusb-1.0.dll
- Update.img
- Config.json
- Imagen de fondo proporcionada por el usuario

Los componentes `FirmwareUpdater.exe` y
`libusb-1.0.dll` proceden del actualizador
oficial de la MX5 suministrado por el usuario.

NexusCore no distribuye estos componentes.

Si no se utilizan las opciones de empaquetado,
el proceso genera únicamente `Update.img`.

---

## 9. Estructura de desarrollo

La arquitectura de NexusCore distingue entre
el núcleo de compatibilidad y los componentes
externos.

### Núcleo

`core-hg04`

Constituye la base de adaptación para el hardware HG04.

### Sistema de construcción

La interfaz:

`python -m nexuscore`

Permite ejecutar las operaciones de construcción
y comprobación disponibles.

### Módulos externos

Los módulos complementarios se mantienen
separados del núcleo principal.

Renexus proporciona el entorno de módulos
e instalación asociado al proyecto.

Esta separación facilita el mantenimiento
y la evolución independiente de ambos componentes.

---

## 10. Estado del proyecto

### NexusCore v1.0

La versión 1.0 constituye la versión actual
de NexusCore.

Esta versión mantiene como objetivo principal
la construcción de una imagen de compatibilidad
para ejecutar el firmware Flex Prime 5.2.0
sobre la plataforma MX5.

El alcance funcional de la versión debe
distinguirse de la compatibilidad completa
del firmware.

En particular, es necesario diferenciar:

- La construcción de una imagen.
- El arranque del sistema.
- La inicialización del hardware.
- El funcionamiento del subsistema de audio.
- La disponibilidad de las interfaces físicas.
- La estabilidad general del dispositivo.

Estas etapas representan aspectos distintos
del proceso de compatibilidad.

La generación correcta de `Update.img`
no implica necesariamente que todas ellas
hayan sido verificadas.

Para consultar el estado de las pruebas,
véase en Renexus:

`docs/ESTADO.md`

