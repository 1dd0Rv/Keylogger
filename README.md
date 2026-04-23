# Keylogger Educativo

Herramienta de ciberseguridad desarrollada con fines educativos para la asignatura **SAD (Seguridad y Alta Disponibilidad)**.  
Demuestra técnicas de captura de teclado, exfiltración de datos y persistencia en sistemas Windows y Linux.

> **Aviso legal:** Esta herramienta está diseñada exclusivamente para entornos controlados y con autorización expresa.  
> Su uso en sistemas ajenos sin permiso es ilegal y puede conllevar responsabilidad penal.

---

## Tabla de contenidos

1. [Descripción](#descripción)
2. [Librería externa](#librería-externa)
3. [Requisitos](#requisitos)
4. [Instalación](#instalación)
5. [Configuración](#configuración)
6. [Ejecución](#ejecución)
7. [Estructura del proyecto](#estructura-del-proyecto)
8. [Funcionamiento interno](#funcionamiento-interno)
9. [Ejemplo de salida](#ejemplo-de-salida)
10. [Dificultades y soluciones](#dificultades-y-soluciones)

---

## Descripción

El keylogger educativo es una aplicación de consola que:

- **Captura** todas las pulsaciones de teclado del sistema y las guarda en un archivo de log con timestamp.
- **Exfiltra** el log periódicamente mediante correo electrónico (SMTP/TLS) o FTP.
- **Persiste** en el sistema añadiéndose al inicio de sesión (registro de Windows o crontab en Linux/macOS).
- **Expone una CLI** con opciones configurables para controlar cada módulo de forma independiente.

El objetivo es comprender cómo funcionan estas técnicas para poder detectarlas y defenderse de ellas.

---

## Librería externa

| Librería | Instalación | Versión mínima | Finalidad |
|----------|-------------|----------------|-----------|
| `pynput` | `pip install pynput` | 1.7 | Captura de pulsaciones de teclado a bajo nivel mediante listeners del sistema operativo |

`pynput` es la pieza central del proyecto: sin ella no es posible interceptar eventos de teclado de forma multiplataforma. Se utiliza en `captura.py` a través de `pynput.keyboard.Listener`.

---

## Requisitos

- Python **3.8** o superior
- pip
- Sistema operativo: Windows, Linux o macOS
- Acceso a internet (opcional, solo para exfiltración por email o FTP)

---

## Instalación

```bash
# 1. Clonar o descomprimir el proyecto
cd proyecto/

# 2. Instalar la dependencia externa
pip install pynput

# 3. (Opcional) Configurar credenciales de exfiltración
cp .env.example .env
# Editar .env con los valores reales antes de ejecutar
```

---

## Configuración

Las credenciales y parámetros se gestionan mediante **variables de entorno** para evitar credenciales en el código fuente.  
Copia `.env.example` a `.env` y rellena los valores:

```bash
# Ruta del archivo de log (por defecto: ~/keylog.txt)
KEYLOG_FILE=/ruta/personalizada/keylog.txt

# Intervalo en segundos entre envíos (por defecto: 60)
KEYLOG_INTERVAL=60

# --- Correo electrónico (SMTP) ---
EMAIL_ENABLED=true
EMAIL_ADDRESS=tucorreo@gmail.com
EMAIL_PASSWORD=contraseña_de_aplicacion   # Contraseña de app de Google, no la cuenta
TO_EMAIL=destino@gmail.com
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587

# --- FTP ---
FTP_ENABLED=false
FTP_SERVER=ftp.ejemplo.com
FTP_USER=usuario
FTP_PASS=contraseña
FTP_PATH=/logs
```

> **Nota:** Para Gmail necesitas una [contraseña de aplicación](https://myaccount.google.com/apppasswords), no la contraseña normal de la cuenta.

---

## Ejecución

```bash
# Modo básico: solo captura local, sin exfiltración ni persistencia
python main.py --no-envio --no-persistencia

# Con exfiltración periódica (requiere .env configurado)
python main.py --no-persistencia

# Con todas las funciones activas
python main.py

# Cambiar el intervalo de envío a 30 segundos
python main.py --intervalo 30

# Ver ayuda
python main.py --ayuda
```

### Opciones disponibles

| Opción | Descripción |
|--------|-------------|
| `--no-persistencia` | No registrar el script en el inicio de sesión |
| `--no-envio` | No lanzar el hilo de exfiltración periódica |
| `--intervalo N` | Segundos entre envíos (por defecto: 60) |
| `--ayuda` | Mostrar la ayuda y salir |

Detener la captura: `Ctrl + C`

---

## Estructura del proyecto

```
proyecto/
├── main.py                   # Punto de entrada — CLI con argparse y panel de estado
├── .env.example              # Plantilla de variables de entorno (sin credenciales reales)
├── README.md                 # Este archivo
└── keylogger_pkg/            # Paquete principal (carpeta con __init__.py)
    ├── __init__.py           # Exporta las funciones públicas del paquete
    ├── config.py             # Lee toda la configuración desde variables de entorno
    ├── captura.py            # Captura de teclado con pynput
    ├── exfiltracion.py       # Envío periódico por SMTP y FTP en hilo daemon
    └── persistencia.py       # Persistencia multiplataforma (Windows registro / Linux crontab)
```

Cada módulo tiene una responsabilidad única y no depende directamente de los demás salvo a través de `config.py`.

---

## Funcionamiento interno

```
main.py
  │
  ├─ persistencia.py ──► Detecta el SO y escribe en registro (Win) o crontab (Linux)
  │
  ├─ exfiltracion.py ──► Lanza un hilo daemon que cada N segundos:
  │                         • Lee keylog.txt
  │                         • Lo envía por SMTP o FTP
  │                         • Vacía el archivo tras el envío
  │
  └─ captura.py ──────► Inicia pynput.keyboard.Listener (bloqueante)
                            • on_press() → logging.info() → keylog.txt
```

### Módulos estándar utilizados

| Módulo | Uso en el proyecto |
|--------|--------------------|
| `os` | Rutas, variables de entorno, tamaño de archivos |
| `sys` | Ruta del intérprete Python actual, salida del proceso |
| `argparse` | Interfaz de línea de comandos |
| `logging` | Escritura de pulsaciones en el archivo de log con timestamp |
| `smtplib` | Conexión y envío SMTP con cifrado TLS |
| `ftplib` | Subida de archivos a servidor FTP |
| `threading` | Hilo daemon para el envío periódico |
| `datetime` | Timestamp en nombres de archivo FTP y asuntos de correo |
| `platform` | Detección del sistema operativo para la persistencia |

---

## Ejemplo de salida

```
==================================================
  Keylogger educativo - SAD
==================================================
  Log:       /home/usuario/keylog.txt
  Intervalo: 60s
  Email:     desactivado
  FTP:       desactivado
==================================================
[+] Persistencia añadida (crontab @reboot)
[*] Capturando teclado... (Ctrl+C para detener)

^C
[*] Detenido por el usuario
```

Contenido de `keylog.txt` tras la captura:

```
2026-04-23 10:15:32,041: Tecla: h
2026-04-23 10:15:32,198: Tecla: o
2026-04-23 10:15:32,312: Tecla: l
2026-04-23 10:15:32,401: Tecla: a
2026-04-23 10:15:32,589: Tecla especial: Key.space
2026-04-23 10:15:32,701: Tecla: m
2026-04-23 10:15:32,819: Tecla: u
2026-04-23 10:15:32,934: Tecla: n
2026-04-23 10:15:33,012: Tecla: d
2026-04-23 10:15:33,128: Tecla: o
2026-04-23 10:15:33,245: Tecla especial: Key.enter
```

---

## Dificultades y soluciones

| Dificultad encontrada | Solución aplicada |
|-----------------------|-------------------|
| Credenciales hardcodeadas en el código | Variables de entorno + plantilla `.env.example` |
| Persistencia solo funcionaba en Windows | Módulo `persistencia.py` con detección de SO mediante `platform` |
| Todo el código en un único archivo | Refactorización en paquete `keylogger_pkg` con módulos separados |
| Sin interacción de usuario | CLI con `argparse` y panel de estado al arrancar |
| Reenvío de entradas ya exfiltradas | El log se vacía tras cada envío exitoso |
| Hilo de envío bloqueaba el proceso principal | Hilo `daemon=True` que muere al cerrar el proceso |
