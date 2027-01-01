import random
import threading
import time

import pyperclip
from pynput.keyboard import Controller, Key, Listener

keyboard = Controller()
typing_lock = threading.Lock()


def type_clipboard():
    if not typing_lock.acquire(blocking=False):
        return

    try:
        text = pyperclip.paste()
        if not text:
            return

        text = text.replace("\r\n", "\n").replace("\r", "\n")

        for char in text:
            if char == "\n":
                keyboard.press(Key.enter)
                keyboard.release(Key.enter)
                time.sleep(0.005)
            elif char == "\t":
                keyboard.press(Key.tab)
                keyboard.release(Key.tab)
                time.sleep(0.01)
            else:
                keyboard.type(char)
                time.sleep(random.uniform(0.005, 0.008))
    finally:
        typing_lock.release()


def on_release(key):
    if key == Key.f8:
        threading.Thread(target=type_clipboard, daemon=True).start()


if __name__ == "__main__":
    with Listener(on_release=on_release) as listener:
        listener.join()
