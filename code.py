# code.py — Firmware principal del TmuxBoard
#
# Hardware:
#   - RP2040 Pro Micro (CircuitPython)
#   - Adafruit NeoTrellis 4x4 (I2C)
#     SDA → GPIO27 (board.GP27)
#     SCL → GPIO26 (board.GP26)
#
# Dependencias (copiar en /lib en el dispositivo):
#   adafruit_neotrellis/  adafruit_seesaw/  adafruit_hid/

import board
import busio
import time
import usb_hid

from adafruit_neotrellis.neotrellis import NeoTrellis
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.consumer_control import ConsumerControl

from config import LAYERS, LAYER_COLORS, LAYER_KEY, TMUX_PREFIX_DELAY

# ---------------------------------------------------------------------------
# Hardware
# ---------------------------------------------------------------------------

i2c = busio.I2C(scl=board.GP27, sda=board.GP26)
trellis = NeoTrellis(i2c)

kbd = Keyboard(usb_hid.devices)
cc  = ConsumerControl(usb_hid.devices)

# ---------------------------------------------------------------------------
# Estado
# ---------------------------------------------------------------------------

current_layer = 0

# ---------------------------------------------------------------------------
# LEDs
# ---------------------------------------------------------------------------

def set_leds(layer):
    colors = LAYER_COLORS[layer]
    for i in range(16):
        trellis.pixels[i] = colors[i]


def flash_key(key, layer):
    """Destella blanco brevemente y restaura el color original."""
    trellis.pixels[key] = (180, 180, 180)
    time.sleep(0.05)
    trellis.pixels[key] = LAYER_COLORS[layer][key]

# ---------------------------------------------------------------------------
# Ejecución de macros
# ---------------------------------------------------------------------------

def send_macro(macro):
    """Ejecuta un macro.

    Formatos aceptados:
      - Lista de acordes:  [(Keycode.CTRL, Keycode.S), ...]
      - Consumer control:  ("consumer", ConsumerControlCode.PLAY_PAUSE)
    """
    if macro is None:
        return

    # Consumer control (media, volumen…)
    if isinstance(macro, tuple) and macro[0] == "consumer":
        cc.send(macro[1])
        return

    # Secuencia de acordes de teclado
    for chord in macro:
        kbd.press(*chord)
        time.sleep(TMUX_PREFIX_DELAY)
        kbd.release_all()
        time.sleep(TMUX_PREFIX_DELAY)

# ---------------------------------------------------------------------------
# Callback de teclas
# ---------------------------------------------------------------------------

def key_callback(key, edge):
    global current_layer

    if edge != NeoTrellis.EDGE_RISING:
        return

    # Tecla de cambio de capa
    if key == LAYER_KEY:
        current_layer = (current_layer + 1) % len(LAYERS)
        set_leds(current_layer)
        return

    # Macro normal
    macro = LAYERS[current_layer].get(key)
    if macro is not None:
        flash_key(key, current_layer)
        send_macro(macro)

# ---------------------------------------------------------------------------
# Inicialización
# ---------------------------------------------------------------------------

# Registrar callbacks para todas las teclas
for i in range(16):
    trellis.activate_key(i, NeoTrellis.EDGE_RISING)
    trellis.callbacks[i] = key_callback

trellis.pixels.brightness = 0.2
set_leds(0)

print("TmuxBoard listo — Capa 0: Base")

# ---------------------------------------------------------------------------
# Sync manual (sin pin INT)
# trellis.sync() requiere INT conectado; usamos read_keypad() directamente.
# Formato de cada byte de evento: bits 7-2 = seesaw_key, bits 1-0 = edge
# Conversión seesaw_key → trellis_key: (seesaw_key // 8)*4 + (seesaw_key % 8)
# ---------------------------------------------------------------------------

def manual_sync():
    events = trellis.read_keypad(16)
    for byte in events:
        if byte == 0xFF:
            continue
        seesaw_key = byte >> 2
        edge = byte & 0x3
        trellis_key = (seesaw_key // 8) * 4 + (seesaw_key % 8)
        if 0 <= trellis_key < 16 and trellis.callbacks[trellis_key] is not None:
            trellis.callbacks[trellis_key](trellis_key, edge)

# ---------------------------------------------------------------------------
# Bucle principal
# ---------------------------------------------------------------------------

while True:
    manual_sync()
    time.sleep(0.02)
