# boot.py — Se ejecuta al arrancar antes que code.py
# Habilita USB HID (teclado + consumer control para media)
import usb_hid

usb_hid.enable((
    usb_hid.Device.KEYBOARD,
    usb_hid.Device.CONSUMER_CONTROL,
))
