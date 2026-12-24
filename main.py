import time
import pyperclip
from pynput.keyboard import Controller, Key
import random

text = pyperclip.paste()

if not text:
    print("剪贴板为空！请先复制你要粘贴的多行代码。")
    exit()

print(f"已读取剪贴板内容（{len(text)} 个字符）")
print("请在 5 秒内切换到文本编辑区，并把光标放到要粘贴的位置...")

for i in range(5, 0, -1):
    print(f"{i}...")
    time.sleep(1)

print("开始模拟...")

keyboard = Controller()

for char in text:
    if char == '\n':
        keyboard.press(Key.enter)
        keyboard.release(Key.enter)
        time.sleep(0.005)
    elif char == '\t':
        keyboard.press(Key.tab)
        keyboard.release(Key.tab)
        time.sleep(0.01)
    else:
        keyboard.type(char)
        time.sleep(random.uniform(0.008, 0.005))
