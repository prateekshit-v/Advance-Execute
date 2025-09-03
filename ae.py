from pynput.keyboard import Key, Controller
import time

keyboard = Controller()

try:
    while True:
        print("Sending Ctrl+C...")  # Just for feedback
        keyboard.press(Key.ctrl)
        keyboard.press('c')
        keyboard.release('c')
        keyboard.release(Key.ctrl)
        time.sleep(1)  # Wait a second before the next press
except KeyboardInterrupt:
    print("Loop stopped by user.")