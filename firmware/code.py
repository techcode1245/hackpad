import board
from kmk.kmk_keyboard import KMKKeyboard
from kmk.modules.macros import Press, Release, Tap, Delay
from kmk.keys import KC
from kmk.modules.macros import Macros
from kmk.modules.encoder import EncoderHandler
from kmk.scanners.keypad import KeysScanner

keyboard = KMKKeyboard()

keyboard.matrix = KeysScanner(
    pins=[
        board.D0,  # SW1 is for Hackclub.com
        board.D1,  # SW2 is for YouTube.com
        board.D2,  # SW3 is for WhatsApp
        board.D3,  # SW4 is to Copy
        board.D4,  # SW5 is to Paste
        board.D5,  # SW6 is to Cut
    ]
)

macros = Macros()
keyboard.modules.append(macros)

encoder_handler = EncoderHandler()
keyboard.modules.append(encoder_handler)

encoder_handler.pins = [
    (board.D6, board.D9, board.D8),
]

Hackclub = KC.MACRO(
    Press(KC.LGUI),
    Tap(KC.SPACE),
    Release(KC.LGUI),
    Delay(0.5),
    Tap(KC.B),
    Tap(KC.R),
    Tap(KC.A),
    Tap(KC.V),
    Tap(KC.E),
    Tap(KC.ENTER),
    Delay(2),
    Press(KC.LGUI),
    Tap(KC.L),
    Release(KC.LGUI),
    Tap(KC.H),
    Tap(KC.A),
    Tap(KC.C),
    Tap(KC.K),
    Tap(KC.C),
    Tap(KC.L),
    Tap(KC.U),
    Tap(KC.B),
    Tap(KC.DOT),
    Tap(KC.C),
    Tap(KC.O),
    Tap(KC.M),
    Tap(KC.ENTER),
)

Youtube = KC.MACRO(
    Press(KC.LGUI),
    Tap(KC.L),
    Release(KC.LGUI),
    Tap(KC.Y),
    Tap(KC.O),
    Tap(KC.U),
    Tap(KC.T),
    Tap(KC.U),
    Tap(KC.B),
    Tap(KC.E),
    Tap(KC.DOT),
    Tap(KC.C),
    Tap(KC.O),
    Tap(KC.M),
    Tap(KC.ENTER),
)

Whatsapp = KC.MACRO(
    Press(KC.LGUI),
    Tap(KC.L),
    Release(KC.LGUI),
    Tap(KC.W),
    Tap(KC.H),
    Tap(KC.A),
    Tap(KC.T),
    Tap(KC.S),
    Tap(KC.A),
    Tap(KC.P),
    Tap(KC.P),
    Tap(KC.DOT),
    Tap(KC.C),
    Tap(KC.O),
    Tap(KC.M),
    Tap(KC.ENTER),
)

keyboard.keymap = [
    [
        Hackclub, Youtube, Whatsapp,
        KC.LGUI(KC.C), KC.LGUI(KC.V), KC.LGUI(KC.X),
    ],
]

encoder_handler.map = [
    ((KC.VOLU, KC.VOLD, KC.MUTE),),
]

if __name__ == '__main__':
    keyboard.go()
