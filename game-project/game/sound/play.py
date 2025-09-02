# game/sound/play.py
def play_sound(sound):
    print("[game/sound/play.py] function play_sound() dipanggil - Modul: game.sound.play")
    name = sound.get("name") if isinstance(sound, dict) else str(sound)
    print(f"[sound] playing: {name}")
