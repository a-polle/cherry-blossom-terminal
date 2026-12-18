#!/usr/bin/env python3
"""Snow and word rain for interactive UTF-8 terminals."""

import argparse
import os
import random
import select
import sys
import termios
import tty
import unicodedata
from dataclasses import dataclass

SNOW = ("❄", "❅", "●", "∘", "*")
PALETTE = {"english": 39, "japanese": 218, "russian": 111, "german": 220}
WORDS = {
    'english': [
        'the', 'be', 'to', 'of', 'and', 'a', 'in', 'that', 'have', 'I',
        'it', 'for', 'not', 'on', 'with', 'he', 'as', 'you', 'do', 'at',
        'this', 'but', 'his', 'by', 'from', 'they', 'she', 'or', 'an', 'will',
        'my', 'one', 'all', 'would', 'there', 'their', 'what', 'so', 'up', 'out',
        'if', 'about', 'who', 'get', 'which', 'go', 'me', 'when', 'make', 'can',
        'like', 'time', 'no', 'just', 'him', 'know', 'take', 'people', 'into', 'year',
        'your', 'good', 'some', 'could', 'them', 'see', 'other', 'than', 'then', 'now',
        'look', 'only', 'come', 'its', 'over', 'think', 'also', 'back', 'after', 'use',
        'two', 'how', 'our', 'work', 'first', 'well', 'way', 'even', 'new', 'want',
        'because', 'any', 'these', 'give', 'day', 'most', 'us', 'is', 'water', 'long'
    ],
    'japanese': [
        'の', 'に', 'は', 'を', 'た', 'が', 'で', 'て', 'と', 'し',
        'れ', 'さ', 'ある', 'いる', 'も', 'する', 'から', 'な', 'こと', 'として',
        'い', 'や', 'れる', 'など', 'なっ', 'ない', 'この', 'ため', 'その', 'あっ',
        'よう', 'また', 'もの', 'という', 'あり', 'まで', 'られ', 'なる', 'へ', 'か',
        'だ', 'これ', 'によって', 'により', 'おり', 'より', 'による', 'ず', 'なり', 'られる',
        'において', 'ば', 'なかっ', 'なら', 'に関する', '特に', 'せ', 'そう', 'きっと', '非常に',
        '今', '人', '日', '国', '出', '年', '分', '後', '前', '時',
        '同', '事', '自分', '社会', '的', '手', '数', '新しい', '高い', '古い',
        '大きい', '小さい', '若い', '新', '古', '高', '安', '長', '短', '広',
        '狭い', '明るい', '暗い', '美しい', '良い', '悪い', '正しい', '間違い', '簡単', '難しい'
    ],
    'russian': [
        'в', 'и', 'не', 'на', 'я', 'быть', 'то', 'он', 'с', 'а',
        'как', 'что', 'по', 'это', 'она', 'этот', 'к', 'но', 'они', 'мы',
        'весь', 'за', 'из', 'у', 'так', 'же', 'от', 'сказать', 'она', 'для',
        'или', 'один', 'там', 'мочь', 'время', 'рука', 'нет', 'самый', 'ещё', 'бы',
        'такой', 'только', 'себя', 'своё', 'какой', 'когда', 'уже', 'для', 'вот', 'кто',
        'да', 'говорить', 'год', 'знать', 'мой', 'до', 'или', 'если', 'идти', 'при',
        'большой', 'жизнь', 'будет', 'тот', 'этого', 'того', 'очень', 'где', 'дом', 'день',
        'два', 'работа', 'правда', 'дело', 'каждый', 'новый', 'жить', 'любить', 'хороший', 'друг',
        'мир', 'между', 'через', 'лицо', 'назад', 'людей', 'человек', 'мужчина', 'женщина', 'ребёнок',
        'голова', 'слово', 'дорога', 'вода', 'более', 'без', 'место', 'думать', 'страна', 'сторона'
    ],
    'german': [
        'der', 'die', 'und', 'in', 'den', 'von', 'zu', 'das', 'mit', 'sich',
        'des', 'auf', 'für', 'ist', 'im', 'dem', 'nicht', 'ein', 'eine', 'als',
        'auch', 'es', 'an', 'werden', 'aus', 'er', 'hat', 'dass', 'sie', 'nach',
        'wird', 'bei', 'einer', 'um', 'am', 'sind', 'noch', 'wie', 'einem', 'über',
        'einen', 'so', 'zum', 'war', 'haben', 'nur', 'oder', 'aber', 'vor', 'zur',
        'bis', 'mehr', 'durch', 'man', 'sein', 'wurde', 'sei', 'hab', 'wenn', 'kann',
        'gegen', 'vom', 'können', 'schon', 'was', 'hier', 'alle', 'seiner', 'einem', 'ihr',
        'ihre', 'dann', 'unter', 'machen', 'selbst', 'schön', 'wieder', 'gut', 'gemacht', 'dort',
        'sollte', 'kommt', 'weil', 'welche', 'gesagt', 'jedoch', 'heute', 'während', 'wäre', 'doch',
        'wollen', 'Menschen', 'Leben', 'Zeit', 'Jahr', 'Jahren', 'Welt', 'Deutschland', 'gehen', 'kommen'
    ]
}


def paint(text, color):
    return f"\033[38;5;{color}m{text}\033[0m"


@dataclass
class Drop:
    text: str
    color: int
    width: int
    x: float
    y: float
    drift: float
    speed: float

    @classmethod
    def spawn(cls, snow, cols):
        if snow:
            text = random.choice(SNOW)
            color = random.choice([231, 195, 117])
        else:
            language = random.choice(list(WORDS))
            text = random.choice(WORDS[language])
            color = PALETTE[language]
        width = sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in text)
        return cls(text, color, width, random.randint(1, max(1, cols - width)),
                   random.uniform(-3, 1), random.uniform(-0.3, 0.3), random.uniform(0.4, 0.8))

    def advance(self, snow):
        if snow and random.random() < 0.1:
            self.drift = max(-1, min(1, self.drift + random.uniform(-0.2, 0.2)))
        self.x += self.drift
        self.y += self.speed


def animate(snow):
    if not sys.stdin.isatty() or not sys.stdout.isatty():
        return
    fd = sys.stdin.fileno()
    saved = termios.tcgetattr(fd)
    drops = []
    legend = " ".join(paint(label, color) for label, color in
                      zip(("English", "日本語", "Русский", "Deutsch"), PALETTE.values()))
    try:
        tty.setcbreak(fd)
        sys.stdout.write("\033[?1049h\033[?25l")
        while True:
            cols, rows = os.get_terminal_size()
            frame = ["\033[H\033[2J"]
            if cols >= 12 and rows >= 6:
                drops.extend(Drop.spawn(snow, cols) for _ in range(1 if snow else 3))
                for drop in drops:
                    drop.advance(snow)
                    x, y = int(drop.x), int(drop.y)
                    if 1 <= x <= cols - drop.width and 1 <= y <= rows - 3:
                        frame.append(f"\033[{y};{x}H" + paint(drop.text, drop.color))
                drops = [d for d in drops if d.y < rows - 2]
                if not snow and cols >= 40:
                    frame.append(f"\033[{rows - 1};1H{legend}")
                if cols >= 28:
                    frame.append(f"\033[{rows};1H" + paint("Press any key to exit", 245))
            sys.stdout.write("".join(frame))
            sys.stdout.flush()
            if select.select([fd], [], [], 0.12 if snow else 0.15)[0]:
                os.read(fd, 32)
                return
    except KeyboardInterrupt:
        pass
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, saved)
        print("\033[0m\033[?25h\033[?1049l", end="", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("theme", choices=("snow", "words"))
    animate(parser.parse_args().theme == "snow")
