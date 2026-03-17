# config.py — Mapeo de teclas, colores y capas
#
# Librerías necesarias (descargar del Adafruit CircuitPython Bundle):
#   adafruit_neotrellis/
#   adafruit_seesaw/
#   adafruit_hid/
#
# Layout físico del NeoTrellis 4x4:
#   [ 0][ 1][ 2][ 3]
#   [ 4][ 5][ 6][ 7]
#   [ 8][ 9][10][11]
#   [12][13][14][15] <- tecla 15 = cambio de capa

from adafruit_hid.keycode import Keycode
from adafruit_hid.consumer_control_code import ConsumerControlCode

# ---------------------------------------------------------------------------
# Constantes
# ---------------------------------------------------------------------------

LAYER_KEY = 15        # Tecla que cambia de capa
TMUX_PREFIX_DELAY = 0.04  # segundos entre Ctrl+B y la tecla destino

# ---------------------------------------------------------------------------
# Helpers para definir macros
# ---------------------------------------------------------------------------

def chord(*keys):
    """Un acorde: todas las teclas pulsadas a la vez."""
    return [keys]

def tmux(*keys):
    """Secuencia tmux: Ctrl+B y luego las teclas dadas juntas."""
    return [
        (Keycode.CONTROL, Keycode.B),
        tuple(keys),
    ]

def consumer(code):
    """Macro de consumer control (media, volumen, etc.)."""
    return ("consumer", code)

# ---------------------------------------------------------------------------
# Colores (R, G, B) en 0-255
# ---------------------------------------------------------------------------

_OFF     = (0,   0,   0)
_YELLOW  = (90,  70,  0)   # siempre para la tecla de capa

# Capa 0 — Base (azul/cian/morado)
_BLUE    = (0,   30,  80)
_CYAN    = (0,   70,  70)
_PURPLE  = (50,  0,   80)
_ORANGE  = (80,  35,  0)

# Capa 1 — Tmux (verdes)
_TEAL    = (0,   60,  50)
_GREEN   = (0,   80,  0)
_LIME    = (30,  90,  0)
_RED     = (80,  10,  0)

LAYER_COLORS = [
    # --- Capa 0: Base ---
    # [ UNDO][ SAVE][ COPY][PASTE]
    # [ TERM][ LOCK][ NTAB][ CTAB]
    # [ FIND][ NWIN][ CWIN][ DEVT]
    # [ PRV ][ PLAY][ NXT ][LAYR]
    [
        _BLUE,   _BLUE,   _BLUE,   _BLUE,    # 0-3  edición
        _CYAN,   _CYAN,   _CYAN,   _CYAN,    # 4-7  sistema/navegador
        _PURPLE, _PURPLE, _PURPLE, _PURPLE,  # 8-11 ventanas
        _ORANGE, _ORANGE, _ORANGE, _YELLOW,  # 12-14 media, 15 capa
    ],
    # --- Capa 1: Tmux ---
    # [ SPLTV][   ↑  ][ SPLTH][ NWIN]
    # [  ←   ][   ↓  ][   →  ][ PWIN]
    # [ ZOOM ][SCROLL][ DETACH][PWIN]
    # [ SWPL ][ KILP ][ KILW ][LAYR]
    [
        _TEAL,  _LIME,  _TEAL,  _GREEN,  # 0-3
        _LIME,  _LIME,  _LIME,  _GREEN,  # 4-7
        _GREEN, _GREEN, _RED,   _GREEN,  # 8-11
        _GREEN, _RED,   _RED,   _YELLOW, # 12-15
    ],
]

# ---------------------------------------------------------------------------
# Definición de capas
# ---------------------------------------------------------------------------

LAYERS = [
    # =========================================================
    # CAPA 0 — Base
    # =========================================================
    {
        # Fila 0: edición
        0:  chord(Keycode.CONTROL, Keycode.Z),              # Deshacer
        1:  chord(Keycode.CONTROL, Keycode.S),              # Guardar
        2:  chord(Keycode.CONTROL, Keycode.C),              # Copiar
        3:  chord(Keycode.CONTROL, Keycode.V),              # Pegar

        # Fila 1: sistema / navegador
        4:  chord(Keycode.CONTROL, Keycode.ALT, Keycode.T),         # Terminal
        5:  chord(Keycode.WINDOWS, Keycode.L),                       # Bloquear pantalla
        6:  chord(Keycode.CONTROL, Keycode.SHIFT, Keycode.T),        # Reabrir pestaña
        7:  chord(Keycode.CONTROL, Keycode.W),                       # Cerrar pestaña

        # Fila 2: ventanas
        8:  chord(Keycode.CONTROL, Keycode.F),                       # Buscar
        9:  chord(Keycode.CONTROL, Keycode.SHIFT, Keycode.N),        # Nueva ventana
        10: chord(Keycode.ALT, Keycode.F4),                          # Cerrar ventana
        11: chord(Keycode.CONTROL, Keycode.SHIFT, Keycode.I),        # DevTools

        # Fila 3: media
        12: consumer(ConsumerControlCode.SCAN_PREVIOUS_TRACK),
        13: consumer(ConsumerControlCode.PLAY_PAUSE),
        14: consumer(ConsumerControlCode.SCAN_NEXT_TRACK),
        # 15: capa (gestionado en code.py)
    },

    # =========================================================
    # CAPA 1 — Tmux
    # =========================================================
    # Layout visual:
    #   [SPLTV][  ↑  ][SPLTH][NWIN]
    #   [  ←  ][  ↓  ][  →  ][PWIN]
    #   [ ZOOM][SCRLL][DTACH][PWND]
    #   [SWPL ][KILP ][KILW ][LAYR]
    {
        # Fila 0
        0:  tmux(Keycode.SHIFT, Keycode.FIVE),   # % → split vertical
        1:  tmux(Keycode.UP_ARROW),              # ↑ panel
        2:  tmux(Keycode.SHIFT, Keycode.QUOTE),  # " → split horizontal
        3:  tmux(Keycode.C),                     # c → nueva ventana

        # Fila 1: navegación (cruz)
        4:  tmux(Keycode.LEFT_ARROW),            # ← panel
        5:  tmux(Keycode.DOWN_ARROW),            # ↓ panel
        6:  tmux(Keycode.RIGHT_ARROW),           # → panel
        7:  tmux(Keycode.N),                     # n → siguiente ventana

        # Fila 2
        8:  tmux(Keycode.Z),                     # z → zoom panel
        9:  tmux(Keycode.LEFT_BRACKET),          # [ → modo scroll/copy
        10: tmux(Keycode.D),                     # d → desconectar sesión
        11: tmux(Keycode.P),                     # p → ventana anterior

        # Fila 3
        12: tmux(Keycode.SHIFT, Keycode.LEFT_BRACKET),  # { → swap panel ←
        13: tmux(Keycode.X),                     # x → matar panel
        14: tmux(Keycode.SHIFT, Keycode.SEVEN),  # & → matar ventana
        # 15: capa (gestionado en code.py)
    },
]
