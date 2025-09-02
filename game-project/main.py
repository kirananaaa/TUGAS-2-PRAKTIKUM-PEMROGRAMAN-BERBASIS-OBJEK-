# main.py - memanggil semua fungsi dari paket game (import semua fungsi dan panggil)
from game.sound.load import load_sound
from game.sound.play import play_sound
from game.sound.pause import pause_sound

from game.image.open import open_image
from game.image.change import change_image
from game.image.close import close_image

from game.level.start import start_level
from game.level.load import load_level
from game.level.over import game_over

if __name__ == "__main__":
    s = load_sound("theme.wav")
    play_sound(s)
    pause_sound()

    pic = open_image("player.png")
    pic = change_image(pic, rotate=90, scale=1.25)
    close_image(pic)

    start_level(1)
    current = load_level(1)
    game_over()
