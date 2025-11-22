import os
import sys
import time
import random

# корректный вывод юникода в Windows
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


# ─── НАСТРОЙКИ ───────────────────────────────────────────────────
TREE_HEIGHT = 12  # высота ёлки
SKY_ROWS = 4  # сколько строк неба со снегом
DELAY = 0.25  # задержка между кадрами (сек)
SNOW_CHARS = ["❄", "•", ".", " "]  # снег
WIDTH = TREE_HEIGHT * 2 + 1  # ширина сцены


# ─── ИГРУШКИ ────────────────────────────────────────────────────
ORNAMENTS = [
    "\033[91mo\033[0m",  # красный
    "\033[93m+\033[0m",  # жёлтый
    "\033[96m●\033[0m",  # голубой
    "\033[92m★\033[0m",  # зелёная звезда-игрушка
]


# ─── ОЧИСТКА ЭКРАНА ──────────────────────────────────────────────
def clear():
    os.system("cls" if os.name == "nt" else "clear")


# ─── РИСОВАНИЕ КАДРА ─────────────────────────────────────────────
def draw_frame():
    clear()

    # небо + снег
    for _ in range(SKY_ROWS):
        line = ""
        for _ in range(WIDTH):
            line += random.choice(SNOW_CHARS) if random.random() < 0.25 else " "
        print(line)

    # звезда на макушке
    print(" " * TREE_HEIGHT + "\033[93m★\033[0m")

    # рисуем ёлку
    for row in range(TREE_HEIGHT):
        spaces = " " * (TREE_HEIGHT - row)
        line = ""
        for _ in range(2 * row + 1):
            # часть зелени заменяем игрушками
            if row > 1 and random.random() < 0.16:
                line += random.choice(ORNAMENTS)
            else:
                line += "\033[92m*\033[0m"  # зелёные веточки
        print(spaces + line)

    # ствол
    for _ in range(2):
        print(" " * (TREE_HEIGHT - 1) + "\033[33m|||\033[0m")


# ─── ЗАПУСК АНИМАЦИИ ─────────────────────────────────────────────
def main():
    try:
        while True:
            draw_frame()
            time.sleep(DELAY)
    except KeyboardInterrupt:
        clear()
        print("❄ С Новым годом! 🎄")


if __name__ == "__main__":
    main()
