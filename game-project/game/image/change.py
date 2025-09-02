# game/image/change.py
def change_image(img, **ops):
    print("[game/image/change.py] function change_image() dipanggil - Modul: game.image.change")
    print(f"[image] change: {img.get('path') if isinstance(img, dict) else img} with {ops}")
    return img
