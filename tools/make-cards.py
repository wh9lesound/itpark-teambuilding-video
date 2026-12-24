# -*- coding: utf-8 -*-
"""Титры-карточки для ролика «Жетон»: PNG 1920×1080, тёмный фон, Avenir Next.
Кладутся на таймлайн как обычные картинки, порядок задан номером в имени файла.
Запуск: python tools/make-cards.py <папка вывода>
"""
import sys, os
from PIL import Image, ImageDraw, ImageFont

W, H = 1920, 1080
BG = (0x0D, 0x11, 0x14)
INK = (0xF2, 0xF5, 0xF6)
MUTE = (0x8C, 0x97, 0x9D)
ACC = (0x46, 0xC0, 0xB4)

TTC = "/System/Library/Fonts/Avenir Next.ttc"


def pick(style_names, default=0):
    """Найти в коллекции начертание по имени."""
    for i in range(12):
        try:
            f = ImageFont.truetype(TTC, 40, index=i)
        except Exception:
            break
        name = " ".join(f.getname()).lower()
        if all(s in name for s in style_names):
            return i
    return default


IDX_REG = pick(["avenir next", "regular"], 0)
IDX_BOLD = pick(["avenir next", "demi bold"], pick(["avenir next", "bold"], 0))


def font(size, bold=False):
    return ImageFont.truetype(TTC, size, index=IDX_BOLD if bold else IDX_REG)


def card(path, lines, size=92, color=INK, bold=False, sub=None,
         sub_size=38, gap=1.30, track=0):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    f = font(size, bold)
    line_h = int(size * gap)
    block_h = line_h * len(lines)
    if sub:
        block_h += int(sub_size * 2.4)
    y = (H - block_h) // 2

    for t in lines:
        if track:
            # ручной трекинг: рисуем посимвольно
            widths = [d.textlength(ch, font=f) + track for ch in t]
            x = (W - (sum(widths) - track)) / 2
            for ch, w in zip(t, widths):
                d.text((x, y), ch, font=f, fill=color)
                x += w
        else:
            w = d.textlength(t, font=f)
            d.text(((W - w) / 2, y), t, font=f, fill=color)
        y += line_h

    if sub:
        fs = font(sub_size)
        y += int(sub_size * 0.9)
        for t in sub:
            w = d.textlength(t, font=fs)
            d.text(((W - w) / 2, y), t, font=fs, fill=MUTE)
            y += int(sub_size * 1.4)

    img.save(path)
    return os.path.basename(path)


def arrow_card(path, left, right, size=210, color=ACC, sub=None, sub_size=38):
    """Две цифры со стрелкой между ними. Стрелка рисуется фигурой:
    в Avenir Next нет глифа →, шрифт подставил бы пустой квадрат."""
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    f = font(size, True)
    gap = size * 0.45
    arrow_w = size * 0.80
    wl = d.textlength(left, font=f)
    wr = d.textlength(right, font=f)
    total = wl + gap + arrow_w + gap + wr
    x = (W - total) / 2
    y = (H - size * 1.30) // 2

    d.text((x, y), left, font=f, fill=color)
    x += wl + gap

    cy = y + size * 0.62
    bar = max(4, int(size * 0.045))
    head = size * 0.26
    d.line([(x, cy), (x + arrow_w - head * 0.6, cy)], fill=color, width=bar)
    d.polygon([(x + arrow_w, cy),
               (x + arrow_w - head, cy - head * 0.52),
               (x + arrow_w - head, cy + head * 0.52)], fill=color)
    x += arrow_w + gap
    d.text((x, y), right, font=f, fill=color)

    if sub:
        fs = font(sub_size)
        sy = y + int(size * 1.30) + int(sub_size * 0.9)
        for t in sub:
            w = d.textlength(t, font=fs)
            d.text(((W - w) / 2, sy), t, font=fs, fill=MUTE)
            sy += int(sub_size * 1.4)
    img.save(path)
    return os.path.basename(path)


out = sys.argv[1] if len(sys.argv) > 1 else "."
os.makedirs(out, exist_ok=True)
p = lambda n: os.path.join(out, n)

made = []
made.append(card(p("01-14-dney.png"), ["14 дней"], size=200, color=ACC, bold=True,
                 sub=["столько я ждал письмо о штрафе"]))
made.append(card(p("02-6-let.png"), ["6 лет"], size=200, color=ACC, bold=True,
                 sub=["вот сколько прошло"]))
made.append(card(p("03-mehanika.png"),
                 ["Есть страны, где всё", "работает механически.", "Мы тоже так жили."],
                 size=86))
made.append(card(p("04-avtomatika.png"),
                 ["Механика стала", "автоматикой."], size=100))
made.append(card(p("05-perestali.png"),
                 ["И мы перестали", "это замечать."], size=100))
made.append(card(p("06-24-iyulya.png"), ["24 июля 2019"], size=150, bold=True,
                 sub=["в Ташкенте открыли первый IT Park"]))
made.append(card(p("07-nas-bylo-nemnogo.png"), ["Нас было немного."], size=110))
made.append(arrow_card(p("08-87-32.png"), "87", "32", size=210,
                       sub=["место страны в рейтинге электронного правительства ООН",
                            "с 2020 по 2026 год"]))
made.append(card(p("09-x54.png"), ["×54"], size=230, color=ACC, bold=True,
                 sub=["во столько раз выросло число иностранных",
                      "IT-компаний в парке"]))
made.append(card(p("10-million.png"), ["1 000 000"], size=190, color=ACC, bold=True,
                 sub=["охват программы One Million Uzbek Coders"]))
made.append(card(p("11-ne-sluchilos-samo.png"), ["Это не случилось само."], size=104))
made.append(card(p("12-kto-pomnit.png"), ["Кто помнит вот это?"], size=104))
made.append(card(p("13-obed.png"), ["Кто найдёт такую монету —", "с меня обед."],
                 size=92, color=ACC))
made.append(card(p("14-uezzhali.png"), ["Раньше отсюда уезжали."], size=100))
made.append(card(p("15-edut.png"), ["Теперь сюда едут."], size=110, color=ACC))
made.append(card(p("16-supersila.png"),
                 ["У каждого из вас есть суперсила —", "качества, которыми вы",
                  "можете выиграть всё."], size=78))
made.append(card(p("17-ostanovites.png"),
                 ["Остановитесь на секунду.", "И просто переосмыслите,",
                  "кем вы являетесь", "и что вы делаете."], size=76, color=ACC))

print(f"Начертания: regular={IDX_REG}, bold={IDX_BOLD}")
print(f"Готово карточек: {len(made)} → {out}")
for m in made:
    print(" ", m)
