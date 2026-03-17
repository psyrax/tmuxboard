# TmuxBoard — Mapa de Teclas

**Hardware:** RP2040 Pro Micro + Adafruit NeoTrellis 4x4
**Tecla 15** (esquina inferior derecha) = **cambia de capa**

---

## Capa 0 — Base 🔵

```
┌─────────────┬─────────────┬─────────────┬─────────────┐
│   0  UNDO   │   1  SAVE   │   2  COPY   │   3  PASTE  │
│   Ctrl+Z    │   Ctrl+S    │   Ctrl+C    │   Ctrl+V    │
├─────────────┼─────────────┼─────────────┼─────────────┤
│  4 TERMINAL │   5  LOCK   │  6  RE-TAB  │ 7 CLOSE TAB │
│ Ctrl+Alt+T  │   Win+L     │ Ctrl+Shift+T│   Ctrl+W    │
├─────────────┼─────────────┼─────────────┼─────────────┤
│   8  FIND   │  9  NEW WIN │ 10 CLOSE WIN│ 11 DEVTOOLS │
│   Ctrl+F    │ Ctrl+Shift+N│   Alt+F4    │Ctrl+Shift+I │
├─────────────┼─────────────┼─────────────┼─────────────┤
│  12  PREV   │  13  PLAY   │  14  NEXT   │  15  LAYER  │
│  ⏮ Media   │  ⏯ Media   │  ⏭ Media   │  ──────→ 1  │
└─────────────┴─────────────┴─────────────┴─────────────┘
```

---

## Capa 1 — Tmux 🟢

> Todas las teclas envían el prefijo **Ctrl+B** automáticamente.

```
┌─────────────┬─────────────┬─────────────┬─────────────┐
│  0 SPL VERT │    1  ↑     │  2 SPL HORIZ│  3 NEW WIN  │
│  Ctrl+B, %  │ Ctrl+B, ↑   │  Ctrl+B, "  │  Ctrl+B, c  │
├─────────────┼─────────────┼─────────────┼─────────────┤
│    4  ←     │    5  ↓     │    6  →     │  7 NEXT WIN │
│ Ctrl+B, ←   │ Ctrl+B, ↓   │ Ctrl+B, →   │  Ctrl+B, n  │
├─────────────┼─────────────┼─────────────┼─────────────┤
│   8  ZOOM   │  9  SCROLL  │  10  DETACH │  11 PREV WIN│
│  Ctrl+B, z  │ Ctrl+B, [   │  Ctrl+B, d  │  Ctrl+B, p  │
├─────────────┼─────────────┼─────────────┼─────────────┤
│  12 SWAP ←  │  13 KILL PNL│  14 KILL WIN│  15  LAYER  │
│  Ctrl+B, {  │  Ctrl+B, x  │  Ctrl+B, &  │  ──────→ 0  │
└─────────────┴─────────────┴─────────────┴─────────────┘
```

### Referencia rápida tmux

| Tecla | Acción               | Tecla | Acción               |
|:-----:|----------------------|:-----:|----------------------|
| ↑↓←→  | Moverse entre paneles| `%`   | Split vertical       |
| `"`   | Split horizontal     | `c`   | Nueva ventana        |
| `z`   | Zoom panel actual    | `[`   | Modo scroll/copia    |
| `d`   | Desconectar sesión   | `n/p` | Ventana sig./ant.    |
| `{`   | Mover panel a la izq.| `x`   | Matar panel          |
| `&`   | Matar ventana        |       |                      |

---

## Colores de los LEDs

| Color    | Significado                        |
|----------|------------------------------------|
| 🔵 Azul  | Capa 0 — atajos de edición         |
| 🩵 Cian  | Capa 0 — sistema / navegador       |
| 🟣 Morado| Capa 0 — ventanas                  |
| 🟠 Naranja| Capa 0 — media                    |
| 🟢 Verde | Capa 1 — tmux (navegación/ventanas)|
| 🔴 Rojo  | Capa 1 — tmux (matar/desconectar)  |
| 🟡 Amarillo | Tecla de cambio de capa (siempre)|
| ⚪ Blanco  | Flash de confirmación al pulsar  |
