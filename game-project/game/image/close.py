# game/image/close.py
def close_image(img):
    print("[game/image/close.py] function close_image() dipanggil - Modul: game.image.close")
    print(f"[image] close: {img.get('path') if isinstance(img, dict) else img}")
