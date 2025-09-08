import keyboard
import mss
import pyautogui

while True:
    if keyboard.is_pressed('space'):
        x, y = pyautogui.position()
        print(x, y)
        while keyboard.is_pressed('space'):
            pass