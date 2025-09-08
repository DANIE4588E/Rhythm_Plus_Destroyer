import keyboard
import mss

y = 1250 # Tune ts
keys = {
    'd': 912,
    'f': 1100,
    'j': 1289,
    'k': 1480
}

target_r = 255
target_g = 255
target_b = 0

threshold = 118 

threshold_sq = threshold ** 2

left = min(keys.values())
right = max(keys.values())
width = right - left + 1
monitor = {"top": y, "left": left, "width": width, "height": 1}

with mss.mss() as sct:
    while True:
        img = sct.grab(monitor)
        for key, x in keys.items():
            offset = (x - left) * 3
            r, g, b = img.rgb[offset:offset+3]  # RGB values (0-255)

            distance_sq = (r - target_r)**2 + (g - target_g)**2 + (b - target_b)**2

            if distance_sq <= threshold_sq:
                keyboard.press(key)
            else:
                keyboard.release(key)
