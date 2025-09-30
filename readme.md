# 🖥️ ParcerOS - Sistema Operativo Simulado

<div align="center">

![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20Mac-lightgrey)
![Status](https://img.shields.io/badge/status-Active-success)

**Un simulador de sistema operativo minimalista con interfaz de terminal interactiva**

[Características](#-características) • [Instalación](#-instalación) • [Uso](#-uso) • [Documentación](#-documentación-técnica) • [Contribuir](#-contribuir)

</div>

---

## 📋 Tabla de Contenidos

- [Descripción](#-descripción)
- [Características](#-características)
- [Requisitos del Sistema](#-requisitos-del-sistema)
- [Instalación](#-instalación)
- [Estructura del Proyecto](#-estructura-del-proyecto)
- [Uso](#-uso)
- [Comandos Disponibles](#-comandos-disponibles)
- [Documentación Técnica](#-documentación-técnica)
- [Librerías Utilizadas](#-librerías-utilizadas)
- [Arquitectura del Sistema](#-arquitectura-del-sistema)
- [Crear Ejecutable](#-crear-ejecutable)
- [Ejemplos de Uso](#-ejemplos-de-uso)
- [Contribuir](#-contribuir)
- [Licencia](#-licencia)
- [Autores](#-autores)

---

## 🎯 Descripción

**ParcerOS** es un simulador de sistema operativo educativo desarrollado en Python que permite a los usuarios interactuar con conceptos fundamentales de sistemas operativos como:

- 📁 **Sistema de archivos** - Creación, eliminación y listado de archivos
- ⚙️ **Gestión de procesos** - Ejecución, detención y eliminación de procesos
- 🎨 **Interfaz colorida** - Terminal con colores ANSI para mejor experiencia de usuario
- 💻 **Simulación realista** - Comportamiento similar a sistemas Unix/Linux

Este proyecto es ideal para estudiantes que quieren comprender cómo funcionan los sistemas operativos a bajo nivel, sin la complejidad de implementar un kernel real.

---

## ✨ Características

### 🎨 Interfaz Visual
- ✅ **Banner ASCII personalizado** al iniciar el sistema
- ✅ **Colores ANSI** en toda la interfaz (verde, cyan, magenta, amarillo, rojo)
- ✅ **Prompt personalizado** con nombre de usuario y hostname
- ✅ **Mensajes informativos** con emojis y estilos visuales
- ✅ **Tablas formateadas** para listados de archivos y procesos

### 📁 Sistema de Archivos
- ✅ Creación de archivos con nombre y tamaño
- ✅ Eliminación de archivos
- ✅ Listado simple y detallado
- ✅ Validación de nombres duplicados
- ✅ Timestamps automáticos de creación

### ⚙️ Gestión de Procesos
- ✅ Creación de procesos con PID único
- ✅ Estados de procesos (running/stopped)
- ✅ Detención de procesos sin eliminarlos
- ✅ Eliminación completa de procesos
- ✅ Visualización del estado actual

### 🔧 Funcionalidades del Sistema
- ✅ Comando de ayuda interactivo
- ✅ Limpieza de terminal
- ✅ Estado general del sistema
- ✅ Información del sistema operativo
- ✅ Manejo de errores robusto

---

## 💻 Requisitos del Sistema

### Software Requerido
- **Python 3.8 o superior**
- **Sistema Operativo:** Windows 10+, Linux (cualquier distribución moderna), macOS 10.12+

### Dependencias
El proyecto utiliza **únicamente librerías estándar de Python**, por lo que no necesitas instalar paquetes adicionales:
- `os` - Interacción con el sistema operativo
- `time` - Delays y animaciones
- `sys` - Funciones del sistema
- `datetime` - Manejo de fechas y horas

---

## 📦 Instalación

### Opción 1: Clonar o Descargar el Repositorio

```bash
# Clonar el repositorio (si está en GitHub)
git clone https://github.com/tu-usuario/ParcerOS.git
cd ParcerOS

# O descargar y extraer el ZIP
```

### Opción 2: Crear la Estructura Manualmente

1. **Crear la estructura de carpetas:**

```
MiniOs_py/
│   main.py
│
├───Archivos/
│   │   archivo.py
│   │   __init__.py
│
├───Procesos/
│   │   proceso.py
│   │   __init__.py
│
└───Terminal/
    │   terminal.py
    │   __init__.py
```

2. **Copiar el código** de cada archivo según la documentación proporcionada

3. **Verificar la instalación:**

```bash
python main.py
```

Si todo está correcto, verás el banner de bienvenida de ParcerOS.

---

## 📂 Estructura del Proyecto

```
MiniOs_py/
│
│   main.py                    # Punto de entrada del programa
│   README.md                  # Este archivo
│
├───Archivos/                  # Módulo de gestión de archivos
│   │   archivo.py            # Clase Archivo con métodos y propiedades
│   │   __init__.py           # Inicializador del módulo
│   │
│   └───__pycache__/          # Cache de bytecode de Python (auto-generado)
│
├───Procesos/                  # Módulo de gestión de procesos
│   │   proceso.py            # Clase Proceso con estados y métodos
│   │   __init__.py           # Inicializador del módulo
│   │
│   └───__pycache__/          # Cache de bytecode de Python (auto-generado)
│
└───Terminal/                  # Módulo de interfaz de terminal
    │   terminal.py           # Lógica principal de la terminal
    │   __init__.py           # Inicializador del módulo
    │
    └───__pycache__/          # Cache de bytecode de Python (auto-generado)
```

### Descripción de Archivos Clave

#### `main.py`
**Propósito:** Punto de entrada del programa
**Funcionalidad:** Importa la clase Terminal y ejecuta el método `iniciar()`

```python
from Terminal.terminal import Terminal

if __name__ == "__main__":
    terminal = Terminal()
    terminal.iniciar()
```

#### `Archivos/archivo.py`
**Propósito:** Definición de la entidad Archivo
**Responsabilidades:**
- Almacenar nombre, tamaño y fecha de creación
- Formatear la representación visual con colores
- Proporcionar el método `__str__()` para impresión

#### `Procesos/proceso.py`
**Propósito:** Definición de la entidad Proceso
**Responsabilidades:**
- Gestionar PID, nombre y estado del proceso
- Implementar el método `detener()` para cambiar estado
- Simular uso de CPU y memoria
- Formatear salida con colores según el estado

#### `Terminal/terminal.py`
**Propósito:** Lógica principal del sistema operativo
**Responsabilidades:**
- Interpretar y ejecutar comandos del usuario
- Gestionar colecciones de archivos y procesos
- Mostrar interfaz visual (banner, prompt, tablas)
- Validar entrada del usuario y manejar errores

---

## 🚀 Uso

### Iniciar ParcerOS

```bash
# Navegar a la carpeta del proyecto
cd MiniOs_py

# Ejecutar el sistema
python main.py
```

### Primera Ejecución

1. El sistema te pedirá ingresar tu **nombre de usuario**
2. Se mostrará el **banner de bienvenida** con animación
3. Aparecerá el **prompt** listo para recibir comandos

```
Por favor ingrese su nombre de usuario 🙍‍♂️: Juan

╔══════════════════════════════════════════════════════════════════════╗
║     ██████╗  █████╗ ██████╗  ██████╗███████╗██████╗  ██████╗ ███████╗
║     [...]
╚══════════════════════════════════════════════════════════════════════╝

[✓] Iniciando sistema operativo...
[✓] Sistema listo para usar

💡 Escribe 'ayuda' para ver los comandos disponibles

Juan@ParcerOS:~$
```

---

## 📖 Comandos Disponibles

### 📁 Gestión de Archivos

#### `crear <nombre> <tamaño>`
Crea un nuevo archivo en el sistema.

**Parámetros:**
- `nombre` (string) - Nombre del archivo (sin espacios)
- `tamaño` (int) - Tamaño en KB

**Ejemplo:**
```bash
Juan@ParcerOS:~$ crear documento.txt 150
✅ Archivo 'documento.txt' creado (150 KB)
```

**Validaciones:**
- El nombre no puede estar vacío
- No pueden existir archivos con el mismo nombre
- El tamaño debe ser un número mayor a 0

---

#### `borrar <nombre>`
Elimina un archivo del sistema.

**Parámetros:**
- `nombre` (string) - Nombre del archivo a eliminar

**Ejemplo:**
```bash
Juan@ParcerOS:~$ borrar documento.txt
✅ Archivo 'documento.txt' eliminado
```

**Validaciones:**
- El archivo debe existir

---

#### `lista`
Lista todos los archivos del sistema (vista simple).

**Ejemplo:**
```bash
Juan@ParcerOS:~$ lista

📁 Archivos:
  ▸ documento.txt
  ▸ imagen.png
  ▸ video.mp4
```

---

#### `lista -l`
Lista todos los archivos con información detallada.

**Ejemplo:**
```bash
Juan@ParcerOS:~$ lista -l

══════════════════════════════════════════════════════════════════════
NOMBRE               TAMAÑO      FECHA CREACIÓN
══════════════════════════════════════════════════════════════════════
  documento.txt          150 KB    2025-09-29 14:30:25
  imagen.png            2500 KB    2025-09-29 14:31:10
  video.mp4            50000 KB    2025-09-29 14:32:45

Total: 3 archivo(s)
══════════════════════════════════════════════════════════════════════
```

---

### ⚙️ Gestión de Procesos

#### `correr <nombre>`
Crea y ejecuta un nuevo proceso.

**Parámetros:**
- `nombre` (string) - Nombre descriptivo del proceso

**Ejemplo:**
```bash
Juan@ParcerOS:~$ correr navegador
✅ Proceso 'navegador' iniciado [PID: 1000]

Juan@ParcerOS:~$ correr editor
✅ Proceso 'editor' iniciado [PID: 1001]
```

**Comportamiento:**
- Asigna automáticamente un PID único (comenzando en 1000)
- El proceso inicia en estado `running`

---

#### `dtner <pid>`
Detiene un proceso sin eliminarlo del sistema.

**Parámetros:**
- `pid` (int) - Process ID del proceso a detener

**Ejemplo:**
```bash
Juan@ParcerOS:~$ dtner 1000
✅ Proceso [PID: 1000] detenido
```

**Validaciones:**
- El PID debe ser un número
- El proceso debe existir
- Si ya está detenido, se muestra un aviso

---

#### `kill <pid>`
Elimina completamente un proceso del sistema.

**Parámetros:**
- `pid` (int) - Process ID del proceso a eliminar

**Ejemplo:**
```bash
Juan@ParcerOS:~$ kill 1000
✅ Proceso 'navegador' [PID: 1000] eliminado
```

**Validaciones:**
- El PID debe ser un número
- El proceso debe existir

---

#### `ps`
Lista todos los procesos (vista simple).

**Ejemplo:**
```bash
Juan@ParcerOS:~$ ps

⚙️  Procesos:
  1000     navegador            stopped
  1001     editor               running
  1002     reproductor          running
```

---

#### `ps -a`
Lista todos los procesos con información detallada.

**Ejemplo:**
```bash
Juan@ParcerOS:~$ ps -a

══════════════════════════════════════════════════════════════════════
PID      NOMBRE               ESTADO       CPU     MEMORIA
══════════════════════════════════════════════════════════════════════
  1000   navegador            stopped        0%      0 MB
  1001   editor               running        0%      0 MB
  1002   reproductor          running        0%      0 MB

Total: 3 proceso(s)
══════════════════════════════════════════════════════════════════════
```

**Nota:** Los valores de CPU y memoria son actualmente simulados (0%)

---

### 🖥️ Comandos del Sistema

#### `ayuda`
Muestra todos los comandos disponibles con su descripción.

**Ejemplo:**
```bash
Juan@ParcerOS:~$ ayuda
```

Despliega una tabla completa con todos los comandos organizados por categorías.

---

#### `limpiar`
Limpia la pantalla de la terminal.

**Ejemplo:**
```bash
Juan@ParcerOS:~$ limpiar
```

**Comportamiento:**
- Windows: Ejecuta `cls`
- Linux/Mac: Ejecuta `clear`

---

#### `estado`
Muestra el estado general del sistema.

**Ejemplo:**
```bash
Juan@ParcerOS:~$ estado

╔══════════════════════════════════════════════════════════════════════╗
║                      ESTADO DEL SISTEMA                              ║
╚══════════════════════════════════════════════════════════════════════╝

📁 Archivos:   3
⚙️  Procesos:   3
   ▸ Activos:  2
   ▸ Detenidos: 1
💾 Espacio usado: 52650 KB
🕐 Fecha/Hora: 2025-09-29 14:45:30

══════════════════════════════════════════════════════════════════════
```

---

#### `acerca`
Muestra información sobre el sistema operativo.

**Ejemplo:**
```bash
Juan@ParcerOS:~$ acerca

╔══════════════════════════════════════════════════════════════════════╗
║                    INFORMACIÓN DEL SISTEMA                           ║
╚══════════════════════════════════════════════════════════════════════╝

Nombre:    ParcerOS
Versión:   1.0.0
Kernel:    Python Simulator
Usuario:   Juan
Licencia:  MIT

══════════════════════════════════════════════════════════════════════
```

---

#### `salir`
Cierra el sistema operativo.

**Ejemplo:**
```bash
Juan@ParcerOS:~$ salir

👋 Apagando sistema...
Sistema apagado. ¡Hasta luego!
```

---

## 🔧 Documentación Técnica

### Clases Principales

#### Clase `Color`

**Ubicación:** `Terminal/terminal.py`, `Archivos/archivo.py`, `Procesos/proceso.py`

**Propósito:** Definir códigos de escape ANSI para colorear la terminal

```python
class Color:
    ROJO = '\033[31m'
    VERDE = '\033[32m'
    AMARILLO = '\033[33m'
    AZUL = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    BLANCO = '\033[37m'
    
    VERDE_B = '\033[92m'    # Brillante
    AMARILLO_B = '\033[93m'
    AZUL_B = '\033[94m'
    
    NEGRITA = '\033[1m'
    RESET = '\033[0m'
```

**Códigos ANSI:**
- `\033[` - Secuencia de escape
- `30-37` - Colores básicos
- `90-97` - Colores brillantes
- `1m` - Texto en negrita
- `0m` - Reset (volver a color normal)

---

#### Clase `Archivo`

**Ubicación:** `Archivos/archivo.py`

```python
class Archivo:
    def __init__(self, nombre, tamaño):
        self.nombre = nombre           # str: Nombre del archivo
        self.tamaño = tamaño          # int: Tamaño en KB
        self.fecha_creacion = ...     # str: Timestamp de creación
```

**Métodos:**
- `__init__(nombre, tamaño)` - Constructor que inicializa el archivo
- `__str__()` - Retorna representación formateada con colores

**Atributos:**
- `nombre` - Identificador único del archivo
- `tamaño` - Espacio que ocupa en KB
- `fecha_creacion` - Fecha y hora de creación (formato: YYYY-MM-DD HH:MM:SS)

---

#### Clase `Proceso`

**Ubicación:** `Procesos/proceso.py`

```python
class Proceso:
    def __init__(self, nombre, pid):
        self.nombre = nombre          # str: Nombre del proceso
        self.pid = pid                # int: Process ID único
        self.estado = "running"       # str: Estado actual
        self.cpu = 0                  # int: Uso de CPU (simulado)
        self.memoria = 0              # int: Uso de memoria (simulado)
        self.fecha_inicio = ...       # str: Timestamp de inicio
```

**Métodos:**
- `__init__(nombre, pid)` - Constructor que inicializa el proceso
- `detener()` - Cambia el estado a "stopped"
- `__str__()` - Retorna representación formateada con colores

**Estados posibles:**
- `running` - Proceso en ejecución (color verde)
- `stopped` - Proceso detenido (color rojo)

---

#### Clase `Terminal`

**Ubicación:** `Terminal/terminal.py`

```python
class Terminal:
    def __init__(self):
        self.archivos = []           # list[Archivo]: Lista de archivos
        self.procesos = []           # list[Proceso]: Lista de procesos
        self.pid_contador = 1000     # int: Contador para PIDs únicos
        self.usuario = ""            # str: Nombre del usuario
        self.hostname = "ParcerOS"   # str: Nombre del sistema
        self.directorio = "~"        # str: Directorio actual
```

**Métodos principales:**

##### Interfaz Visual
- `banner_inicio()` - Muestra el banner ASCII con animación
- `prompt()` - Retorna el string del prompt colorizado
- `linea_decorativa(char, longitud)` - Dibuja líneas decorativas
- `clear()` - Limpia la terminal

##### Comandos de Archivos
- `touch(args)` - Crea un archivo nuevo
- `rm(args)` - Elimina un archivo
- `ls(args)` - Lista archivos (simple o detallado)

##### Comandos de Procesos
- `run(args)` - Crea y ejecuta un proceso
- `stop(args)` - Detiene un proceso
- `kill(args)` - Elimina un proceso
- `ps(args)` - Lista procesos (simple o detallado)

##### Comandos del Sistema
- `help()` - Muestra la ayuda
- `status()` - Muestra estado del sistema
- `about()` - Muestra información del SO

##### Motor de Comandos
- `ejecutar_comando(comando)` - Parser e intérprete de comandos
- `iniciar()` - Bucle principal de la terminal

---

## 📚 Librerías Utilizadas

ParcerOS utiliza **únicamente librerías estándar de Python**, lo que significa que no necesitas instalar paquetes externos. Esto hace que el proyecto sea:
- ✅ **Ligero** - Sin dependencias adicionales
- ✅ **Portable** - Funciona en cualquier instalación de Python
- ✅ **Rápido** - No requiere tiempo de instalación

### 1. `os` - Interfaz del Sistema Operativo

**Propósito:** Interactuar con funcionalidades del sistema operativo subyacente.

**Uso en ParcerOS:**
```python
import os

# Limpiar la terminal
os.system('cls' if os.name == 'nt' else 'clear')

# Detectar el sistema operativo
if os.name == 'nt':  # Windows
    os.system('color')  # Habilitar colores ANSI
```

**Funciones utilizadas:**
- `os.system(comando)` - Ejecuta un comando del sistema
  - `cls` en Windows para limpiar pantalla
  - `clear` en Linux/Mac para limpiar pantalla
  - `color` en Windows para habilitar colores ANSI
  
- `os.name` - Detecta el sistema operativo
  - Retorna `'nt'` en Windows
  - Retorna `'posix'` en Linux/Mac

**¿Por qué es necesaria?**
- Permite crear una experiencia multiplataforma
- Habilita funcionalidades nativas del sistema
- Gestiona diferencias entre Windows y Unix

---

### 2. `time` - Funciones de Tiempo

**Propósito:** Manejar delays, pausas y medición de tiempo.

**Uso en ParcerOS:**
```python
import time

# Pausas para animaciones
time.sleep(0.5)  # Pausa de medio segundo
time.sleep(0.3)  # Pausa de 0.3 segundos

# Ejemplo en el banner de inicio
print("[✓] Iniciando sistema operativo...")
time.sleep(0.3)  # Simula carga
print("[✓] Cargando módulos del kernel...")
time.sleep(0.3)  # Simula carga
```

**Funciones utilizadas:**
- `time.sleep(segundos)` - Pausa la ejecución por X segundos

**¿Por qué es necesaria?**
- Crea **animaciones suaves** en el banner de inicio
- Simula procesos de **carga realistas**
- Mejora la **experiencia de usuario** con delays estratégicos
- Permite que el usuario **lea mensajes importantes** antes de continuar

---

### 3. `sys` - Parámetros y Funciones del Sistema

**Propósito:** Acceder a variables y funciones del intérprete de Python.

**Uso en ParcerOS:**
```python
import sys

# Escribir sin salto de línea automático
sys.stdout.write(char)
sys.stdout.flush()
```

**Funciones utilizadas:**
- `sys.stdout.write(texto)` - Escribe en la salida estándar sin añadir `\n`
- `sys.stdout.flush()` - Fuerza el vaciado del buffer de salida

**¿Por qué es necesaria?**
- Permite crear **animaciones letra por letra** (si decides implementar typing effect)
- Da **control preciso sobre la salida** de texto
- Evita el comportamiento por defecto de `print()` que añade saltos de línea

**Nota:** Actualmente `sys` está importado pero no se usa activamente. Se dejó preparado para futuras animaciones de texto.

---

### 4. `datetime` - Manejo de Fechas y Horas

**Propósito:** Trabajar con fechas, horas y timestamps.

**Uso en ParcerOS:**
```python
from datetime import datetime

# Obtener timestamp actual
fecha_creacion = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
# Resultado: "2025-09-29 14:30:25"

# En la clase Archivo
self.fecha_creacion = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# En el comando 'estado'
print(f"🕐 Fecha/Hora: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
```

**Funciones utilizadas:**
- `datetime.now()` - Obtiene la fecha y hora actual
- `.strftime(formato)` - Formatea la fecha según un patrón

**Formato usado: `"%Y-%m-%d %H:%M:%S"`**
- `%Y` - Año con 4 dígitos (2025)
- `%m` - Mes con 2 dígitos (09)
- `%d` - Día con 2 dígitos (29)
- `%H` - Hora en formato 24h (14)
- `%M` - Minutos (30)
- `%S` - Segundos (25)

**¿Por qué es necesaria?**
- Registra **cuándo se creó cada archivo**
- Marca **cuándo inició cada proceso**
- Muestra la **hora actual del sistema** en el comando `estado`
- Proporciona **auditoría temporal** de las operaciones

---

### Tabla Resumen de Librerías

| Librería | Función Principal | Uso en ParcerOS | ¿Es Necesaria? |
|----------|------------------|-----------------|----------------|
| `os` | Interacción con el SO | Limpiar pantalla, detectar Windows/Linux | ✅ Sí - Multiplataforma |
| `time` | Delays y pausas | Animaciones del banner, simulación de carga | ⚠️ Opcional - Mejora UX |
| `sys` | Control del intérprete | Escritura precisa en stdout | ⚠️ Preparada - No usada actualmente |
| `datetime` | Manejo de fechas | Timestamps de archivos y procesos | ✅ Sí - Auditoría temporal |

---

### ¿Por qué NO usar librerías externas?

**Ventajas de usar solo librerías estándar:**

1. **Sin instalación adicional**
   - No necesitas `pip install` nada
   - Funciona inmediatamente después de clonar

2. **Máxima compatibilidad**
   - Funciona en cualquier versión de Python 3.8+
   - No hay conflictos de versiones

3. **Portabilidad total**
   - El código funciona igual en Windows, Linux y Mac
   - No depende de paquetes que puedan romperse

4. **Ligero y rápido**
   - Sin megabytes de dependencias
   - Inicia instantáneamente

5. **Educativo**
   - Muestra que puedes hacer mucho con lo básico
   - Enseña a usar las herramientas estándar de Python

---

## 🏗️ Arquitectura del Sistema

### Diagrama de Módulos

```
┌─────────────────────────────────────────────────────────────┐
│                         main.py                             │
│                   (Punto de Entrada)                        │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           │ importa y ejecuta
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                    Terminal/terminal.py                     │
│              (Lógica Principal del Sistema)                 │
│                                                             │
│  • Intérprete de comandos                                  │
│  • Gestión de interfaz visual                              │
│  • Coordinación de módulos                                 │
└───────────────────┬──────────────────┬──────────────────────┘
                    │                  │
         ┌──────────┘                  └──────────┐
         │                                        │
         ▼                                        ▼
┌──────────────────────┐              ┌──────────────────────┐
│ Archivos/archivo.py  │              │ Procesos/proceso.py  │
│                      │              │                      │
│  • Clase Archivo     │              │  • Clase Proceso     │
│  • Propiedades       │              │  • Estados           │
│  • Visualización     │              │  • Métodos control   │
└──────────────────────┘              └──────────────────────┘
```

### Flujo de Ejecución

```
1. Usuario ejecuta: python main.py
                          ↓
2. main.py importa Terminal y llama terminal.iniciar()
                          ↓
3. Terminal solicita nombre de usuario
                          ↓
4. Terminal muestra banner de bienvenida
                          ↓
5. Entra en bucle infinito esperando comandos
                          ↓
6. Usuario ingresa comando (ej: "crear archivo.txt 100")
                          ↓
7. Terminal.ejecutar_comando() parsea el input
                          ↓
8. Se identifica el comando "crear" y llama Terminal.touch()
                          ↓
9. Se valida la entrada (nombre único, tamaño válido)
                          ↓
10. Se crea instancia de Archivo
                          ↓
11. Se añade a la lista Terminal.archivos
                          ↓
12. Se muestra mensaje de confirmación con colores
                          ↓
13. Vuelve al prompt esperando siguiente comando
```

### Patrón de Diseño

ParcerOS utiliza principalmente el **patrón Command**:

- **Invoker:** La clase `Terminal` que recibe comandos del usuario
- **Commands:** Cada método de Terminal (touch, rm, run, etc.) es un comando
- **Receiver:** Las clases `Archivo` y `Proceso` que reciben las acciones
- **Client:** El usuario que escribe comandos en la terminal

---

## 🔨 Crear Ejecutable

### Con PyInstaller (Recomendado)

PyInstaller convierte tu script Python en un ejecutable standalone que funciona sin tener Python instalado.

#### 1. Instalar PyInstaller

```bash
pip install pyinstaller
```

