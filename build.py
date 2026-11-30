# /// script
# requires-python = ">=3.11"
# dependencies = ["fonttools==4.68.0", "brotli==1.2.1", "pillow==13.0.0"]
# ///
"""Makes Polyglot 8-bit's files from the PNG sheets in the fonts' folders: `uv run build.py`. Beside each sheet it
writes the font as WOFF2, TTF and BDF, a picture of it for README.md, and in the font's `raw` folder the upright faces as bytes and as C headers, in
the sheet's order and in each of CODEPAGES. It writes sheet.txt, sheet.h, COVERAGE.md, favicon.png and the pack's page too: index.html
and a folder with the page in each other language of texts.py.
README.md has the sheets' layout."""

import html
import json
import re
import unicodedata
from pathlib import Path

from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from PIL import Image, ImageColor

from texts import TEXTS

ROOT = Path(__file__).parent
SITE = "https://pixelmatter.org/fonts/"
REPO = "https://github.com/Pixel-Matter/polyglot-8bit-fonts"
PIXEL = 128  # font units in a pixel: a glyph's cell is 8 pixels high, the em

# A sheet's characters, 16 to a row. README.md says which row has what.
SHEET = [*range(0x20, 0x7F), 0xA9,
         0xA0, 0xA1, 0xBF, 0xA3, 0x20AC, 0xA5, 0xB0, 0xA7, 0xB7, 0xD7, 0x10C, 0x10D, 0x160, 0x161, 0x17D, 0x17E,
         0x104, 0x105, 0x106, 0x107, 0x118, 0x119, 0x141, 0x142, 0x143, 0x144, 0x15A, 0x15B, 0x179, 0x17A, 0x17B, 0x17C,
         *range(0xC0, 0xD0), 0x110, *range(0xD1, 0xD7), 0x130, *range(0xD8, 0xDD), 0x11E, 0x15E, 0xDF,
         *range(0xE0, 0xF0), 0x111, *range(0xF1, 0xF7), 0x131, *range(0xF8, 0xFD), 0x11F, 0x15F, 0xFF,
         *range(0x400, 0x460),
         0x490, 0x491, 0x492, 0x493, 0x49A, 0x49B, 0x4A2, 0x4A3, 0x4AE, 0x4AF, 0x4B0, 0x4B1, 0x4BA, 0x4BB, 0x4D8, 0x4D9,
         0x4E8, 0x4E9, 0x2014, 0xAB, 0xBB, 0x2018, 0x2019, 0x201C, 0x201D, 0x201E, 0x2026, 0x2116,
         0x496, 0x497, 0x4B2, 0x4B3]
SPACES = {0x20, 0xA0}

GPL = ("GPL-3.0-or-later", "GNU General Public License, version 3 or later",
       "https://www.gnu.org/licenses/gpl-3.0.html")
MIT = ("MIT", "MIT License", "https://opensource.org/license/mit")
CC0 = ("CC0-1.0", "CC0 1.0 Universal", "https://creativecommons.org/publicdomain/zero/1.0/")
ZESARUX = "From ZEsarUX's charset.c, Copyright (C) 2013 Cesar Hernandez Bano"
Z88 = "The Cambridge Z88 ROM's bold font, from ZEsarUX's charset.c, Copyright (C) 2013 Cesar Hernandez Bano"
EXTENDED = "Extended Latin and Cyrillic by Pixel Matter, 2026"


def bold(rows):
    """Each row widened a pixel to the right, into the column that the ZX Spectrum's glyphs leave empty."""
    return [byte | byte >> 1 for byte in rows]


def bold_6x8(rows):
    """Each pixel widened toward the glyph's middle, so that the column between letters, the cell's last, stays
    empty: columns 0 to 3 a pixel right, 5 and 6 a pixel left, and 4 as it is."""
    return [byte | (byte & 0xF0) >> 1 | (byte & 0x06) << 1 for byte in rows]


def italic(rows):
    """The top four rows a pixel right of the bottom four, as 8-bit computers slant text. The bottom moves left, a
    pixel out of the cell where a glyph fills its first column, so that a bold glyph keeps its right edge."""
    return rows[:4] + [byte << 1 for byte in rows[4:]]


ALL_STYLES = ["Regular", "Bold", "Italic", "Bold Italic"]
# Each font's folder and file, family, cell width, faces, how a bold glyph is made from a regular one, copyright,
# and license. Its first face is its sheet's: the Cambridge Z88's and TIC-80's fonts are
# bold themselves, and MSX's and PICO-8's have no bold. A bold beside a regular is drawn in its own sheet,
# `<file>-bold.png`, and a glyph it lacks is made from the regular's. An italic is made from the upright face.
FAMILIES = [
    ("zx-spectrum", "ZX Spectrum", 8, ALL_STYLES, bold, ZESARUX, GPL),
    ("zx-spectrum-6x8", "ZX Spectrum 6x8", 6, ALL_STYLES, bold_6x8, ZESARUX, GPL),
    ("msx", "MSX", 6, ["Regular"], None, ZESARUX, GPL),
    ("cambridge-z88", "Cambridge Z88", 6, ["Bold"], None, Z88, GPL),
    ("pico-8", "PICO-8", 4, ["Regular"], None, "PICO-8's font, by Lexaloffle Games", CC0),
    ("tic-80", "TIC-80", 6, ["Bold"], None, "From TIC-80, Copyright (c) 2017 Vadim Grigoruk", MIT),
]

# The code pages of the fonts' languages that the raw files come in: Python's codec and the code page's usual name.
CODEPAGES = {
    "cp1251": "Windows-1251, Cyrillic",
    "koi8_r": "KOI8-R, Russian",
    "koi8_u": "KOI8-U, Ukrainian",
    "cp866": "CP866, DOS Cyrillic",
    "cp1125": "CP1125, DOS Ukrainian",
    "cp855": "CP855, DOS Cyrillic",
    "iso8859_5": "ISO 8859-5, Cyrillic",
    "mac_cyrillic": "Mac OS Cyrillic",
    "kz1048": "KZ-1048, Kazakh",
    "ptcp154": "PT154, Asian Cyrillic",
    "cp1252": "Windows-1252, Western European",
    "latin_1": "ISO 8859-1, Latin-1",
    "iso8859_15": "ISO 8859-15, Latin-9",
    "cp437": "CP437, IBM PC",
    "cp850": "CP850, DOS Western European",
    "cp1250": "Windows-1250, Central European",
    "iso8859_2": "ISO 8859-2, Latin-2",
    "cp852": "CP852, DOS Central European",
    "cp1254": "Windows-1254, Turkish",
    "iso8859_9": "ISO 8859-9, Latin-5 Turkish",
    "cp857": "CP857, DOS Turkish",
}

# The languages the page shows: each one's code, a sentence with its letters, its alphabet's capitals (for a Latin
# one, the letters past A to Z), and the small letters where they are not the capitals' lower case. main() checks
# that the sheet has them all.
AZ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
LANGUAGES = {
    "Russian": ("ru", "Съешь же ещё этих мягких французских булок, да выпей чаю. № 5 — «Ёж»",
                "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ", None),
    "Ukrainian": ("uk", "Чуєш їх, доцю, га? Кумедна ж ти, прощайся без ґольфів!",
                  "АБВГҐДЕЄЖЗИІЇЙКЛМНОПРСТУФХЦЧШЩЬЮЯ", None),
    "Belarusian": ("be", "У Іўі худы жвавы чорт у зялёнай камізэльцы пабег пад'есці фаршу з юшкай.",
                   "АБВГДЕЁЖЗІЙКЛМНОПРСТУЎФХЦЧШЫЬЭЮЯ", None),
    "Bulgarian": ("bg", "Ах, чудна българска земьо, полюшвай цъфтящи жита.", "АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЬЮЯ", None),
    "Serbian Cyrillic": ("sr", "Љубазни фењерџија чађавог лица хоће да ми покаже штос.",
                         "АБВГДЂЕЖЗИЈКЛЉМНЊОПРСТЋУФХЦЧЏШ", None),
    "Macedonian": ("mk", "Ѕидарски пејзаж: шугав билмез со чудење џвака ќофте и кељ на туѓ цех.",
                   "АБВГДЃЕЖЗЅИЈКЛЉМНЊОПРСТЌУФХЦЧЏШ", None),
    "Kazakh": ("kk", "Барлық адамдар тумысынан азат және қадір-қасиеті мен құқықтары тең болып дүниеге келеді.",
               "АӘБВГҒДЕЁЖЗИЙКҚЛМНҢОӨПРСТУҰҮФХҺЦЧШЩЪЫІЬЭЮЯ", None),
    "Tatar": ("tt", "Барлык кешеләр дә азат һәм үз абруйлары һәм хокуклары ягыннан тигез булып туалар.",
              "АӘБВГДЕЁЖҖЗИЙКЛМНҢОӨПРСТУҮФХҺЦЧШЩЪЫЬЭЮЯ", None),
    "Uzbek": ("uz", "Барча одамлар эркин, қадр-қиммат ва ҳуқуқларда тенг бўлиб туғиладилар.",
              "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЪЬЭЮЯЎҚҒҲ", None),
    "Polish": ("pl", "Zażółć gęślą jaźń. Pchnąć w tę łódź jeża lub ośm skrzyń fig.",
               "AĄBCĆDEĘFGHIJKLŁMNŃOÓPRSŚTUWYZŹŻ", None),
    "Serbian, Croatian, Bosnian and Slovene": ("hr", "Ljubazni fenjerdžija čađavog lica hoće da mi pokaže štos.",
                                               "ABCČĆDĐEFGHIJKLMNOPRSŠTUVZŽ", None),
    "Turkish": ("tr", "Pijamalı hasta yağız şoföre çabucak güvendi.",
                "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ", "abcçdefgğhıijklmnoöprsştuüvyz"),
    "German": ("de", "Falsches Üben von Xylophonmusik quält jeden größeren Zwerg.", AZ + "ÄÖÜ", AZ.lower() + "äöüß"),
    "French": ("fr", "Zut ! Je crois que le chien Sambuca préfère le whisky revigorant au doux porto.",
               AZ + "ÀÂÇÉÈÊËÎÏÔÙÛÜ", None),
    "Spanish": ("es", "El veloz murciélago hindú comía feliz cardillo y kiwi. ¡La cigüeña tocaba el saxofón!",
                AZ + "ÁÉÍÑÓÚÜ", None),
    "Portuguese": ("pt", "À noite, vovô Kowalsky vê o ímã cair no pé do pinguim queixoso e vovó põe açúcar no chá.",
                   AZ + "ÀÁÂÃÇÉÊÍÓÔÕÚ", None),
    "Swedish, Danish and Norwegian": ("sv", "Flygande bäckasiner söka hwila på mjuka tuvor. Blåbærsyltetøy, æble.",
                                      AZ + "ÅÄÖÆØ", None),
    "English": ("en", "The quick brown fox jumps over the lazy dog. £5 or €6 © 1982", AZ, None),
}
# What the page says of the fonts in each language, for someone who looks for them in it.
NATIVE = {
    "Russian": "Русский 8-битный шрифт: пиксельный шрифт с кириллицей",
    "Ukrainian": "Український 8-бітний шрифт: піксельний шрифт з кирилицею",
    "Belarusian": "Беларускі 8-бітны шрыфт: піксельны шрыфт з кірыліцай",
    "Bulgarian": "Български 8-битов шрифт: пикселен шрифт с кирилица",
    "Serbian Cyrillic": "Српски 8-битни фонт: пикселни фонт са ћирилицом",
    "Macedonian": "Македонски 8-битен фонт: пикселен фонт со кирилица",
    "Kazakh": "Қазақша 8-биттік қаріп: кириллицасы бар пиксельдік қаріп",
    "Tatar": "Татарча 8-битлы шрифт: кириллицалы пиксель шрифты",
    "Uzbek": "Ўзбекча 8-битли шрифт: кирилл ёзувидаги пиксел шрифт",
    "Polish": "Polska czcionka 8-bitowa: font pikselowy z polskimi znakami",
    "Serbian, Croatian, Bosnian and Slovene": "8-bitni font za srpski, hrvatski, bosanski i slovenski: piksel font "
                                              "sa č, ć, đ, š, ž",
    "Turkish": "Türkçe 8-bit yazı tipi: Türkçe karakterli piksel font",
    "German": "Deutsche 8-Bit-Schrift: Pixelfont mit Umlauten und ß",
    "French": "Police 8 bits en français : police pixel avec accents",
    "Spanish": "Fuente de 8 bits en español: tipografía pixel con ñ y acentos",
    "Portuguese": "Fonte de 8 bits em português: fonte pixel com acentos",
    "Swedish, Danish and Norwegian": "8-bitars typsnitt på svenska, 8-bit skrifttype på dansk og norsk: pixelfont "
                                     "med å, ä, ö, æ, ø",
    "English": "English 8-bit font: pixel font of the ZX Spectrum, MSX, Z88, PICO-8 and TIC-80",
}
# Other languages whose letters the sheet has, by the letters past ASCII that main() checks.
ALSO = {"Kyrgyz": "ңөүё", "Mongolian": "өүё", "Italian": "àèéìíîòóùú", "Dutch": "áéëïóöü", "Finnish": "äöåšž",
        "Estonian": "äöüõšž", "Albanian": "ëç", "Catalan": "àçèéíïòóúü·"}

# Each font's screen on the page: its machine's columns and rows of text, the size of the font's pixel beside the
# other screens', and the machine's own lines after the text.
CURSOR = '<span class="cur">&nbsp;</span>'
SCREENS = {
    "zx-spectrum": (32, 24, 1, '<div class="status">0 OK, 0:1</div>'),
    "zx-spectrum-6x8": (42, 24, 1, '<div class="status">0 OK, 0:1</div>'),
    "msx": (40, 24, 1,
            f'<div>Ok</div><div>{CURSOR}</div><div class="status">color  auto   goto   list   run</div>'),
    "cambridge-z88": (106, 8, 1, f"<div>{CURSOR}</div>"),
    "pico-8": (32, 16, 2, f"<div>&gt; {CURSOR}</div>"),
    "tic-80": (40, 17, 1, f"<div>&gt;{CURSOR}</div>"),
}


# What README.md shows of each font, `<file>/specimen.png`: these lines on its machine's screen, whose two colors
# page.html has too, with the font's pixel as 2 of the picture's, times the screen's size.
SPECIMEN = ["{family}", "", "The quick brown fox jumps over the lazy dog.", "Съешь ещё этих мягких французских булок.",
            "Чуєш їх, доцю, га? Қазақша, татарча, ўзбекча.", "Zażółć gęślą jaźń. Größe, Ärger, Öl, Füße.",
            "Çabucak güvendi. Voix ambiguë, señor, ação.", "", "ABCDEFGHIJKLMNOPQRSTUVWXYZ 0123456789",
            "abcdefghijklmnopqrstuvwxyz !?&@#%*+-=/"]
COLORS = {"zx-spectrum": ("#d7d7d7", "#000000"), "zx-spectrum-6x8": ("#d7d7d7", "#000000"),
          "msx": ("#5455ed", "#ffffff"), "cambridge-z88": ("#b4c2ad", "#1b2350"), "pico-8": ("#000000", "#c2c3c7"),
          "tic-80": ("#1a1c2c", "#f4f4f4")}


def specimen_image(path, family, glyphs, width, file):
    """A font's picture for README.md: SPECIMEN in its glyphs, a cell from each edge."""
    lines = [line.format(family=family) for line in SPECIMEN]
    back, fore = map(ImageColor.getrgb, COLORS[file])
    image = Image.new("RGB", ((max(map(len, lines)) + 2) * width, (len(lines) + 2) * 8), back)
    for row, line in enumerate(lines, 1):
        for column, character in enumerate(line, 1):
            for y, bits in enumerate(glyphs[ord(character)]):
                for x in range(width):
                    if bits & 0x80 >> x:
                        image.putpixel((column * width + x, row * 8 + y), fore)
    scale = 2 * SCREENS[file][2]
    image.resize((image.width * scale, image.height * scale), Image.NEAREST).save(path, optimize=True)


def favicon(glyph):
    """The page's icon, favicon.png: a 6 by 8 glyph in white on the page's dark, in the middle of 8 by 8 pixels,
    each as 8 of the picture's."""
    image = Image.new("RGB", (8, 8), "#0c0c14")
    for y, bits in enumerate(glyph):
        for x in range(6):
            if bits & 0x80 >> x:
                image.putpixel((1 + x, y), (255, 255, 255))
    image.resize((64, 64), Image.NEAREST).save(ROOT / "favicon.png", optimize=True)


def specimen(language):
    """What a screen shows of a language: its sentence, its alphabet, and the digits and signs."""
    _, sample, capitals, small = LANGUAGES[language]
    return f"{sample}\n\n{capitals}\n{small or capitals.lower()}\n\n0123456789 !?&@#%*+-=/ «»“”—…№ €£¥©"


def sheet(path, width):
    """The glyphs of a PNG with a pixel for each of theirs, in SHEET's cells of `width` by 8: by code point, a row a
    byte from the top, its high bit leftmost. A dark, opaque pixel is set. An empty cell is a character the font
    lacks, except a space."""
    image = Image.open(path).convert("LA")
    size = (16 * width, -(-len(SHEET) // 16) * 8)
    assert image.size == size, f"{path} must be {size[0]}x{size[1]} pixels"
    glyphs = {}
    for i, code in enumerate(SHEET):
        rows = [sum(1 << (7 - x) for x in range(width)
                    if (pixel := image.getpixel((i % 16 * width + x, i // 16 * 8 + y)))[0] < 128 and pixel[1] >= 128)
                for y in range(8)]
        if any(rows) or code in SPACES:
            glyphs[code] = rows
    return glyphs


def draw(rows):
    """A glyph's outline from its rows: the pixels' squares, without the edges that two of them share, so that
    neighbouring pixels leave no seam. The baseline is under the seventh row. A pixel left of the cell, which italic
    makes, overhangs the glyph before."""
    pixels = {(x, 6 - y) for y, byte in enumerate(rows) for x in range(-8, 8) if byte >> (7 - x) & 1}
    edges = set()
    for x, y in pixels:
        corners = [(x, y), (x, y + 1), (x + 1, y + 1), (x + 1, y)]  # clockwise, as TrueType draws an outline
        for edge in zip(corners, corners[1:] + corners[:1]):
            if edge[::-1] in edges:
                edges.remove(edge[::-1])
            else:
                edges.add(edge)
    following = {}
    for start, end in edges:
        following.setdefault(start, []).append(end)
    pen = TTGlyphPen(None)
    area = 0
    while following:
        contour = [next(iter(following))]
        while True:
            point = following[contour[-1]].pop()
            if not following[contour[-1]]:
                del following[contour[-1]]
            if point == contour[0]:
                break
            contour.append(point)
        area += sum(a[1] * b[0] - a[0] * b[1] for a, b in zip(contour, contour[1:] + contour[:1]))
        # Only the corners: a point in the middle of a straight edge adds nothing.
        corners = [p for i, p in enumerate(contour)
                   if not (contour[i - 1][0] == p[0] == contour[(i + 1) % len(contour)][0]
                           or contour[i - 1][1] == p[1] == contour[(i + 1) % len(contour)][1])]
        pen.moveTo((corners[0][0] * PIXEL, corners[0][1] * PIXEL))
        for x, y in corners[1:]:
            pen.lineTo((x * PIXEL, y * PIXEL))
        pen.closePath()
    assert area == 2 * len(pixels), "an outline must cover its pixels, clockwise"
    return pen.glyph()


def outline_fonts(path, family, rows, width, style, copyright, license):
    """`path`.ttf and `path`.woff2: a font with a glyph for each code point's rows, in a cell `width` pixels wide."""
    is_bold, is_italic = "Bold" in style, "Italic" in style
    names = {code: f"uni{code:04X}" for code in rows}
    builder = FontBuilder(8 * PIXEL, isTTF=True)
    builder.setupGlyphOrder([".notdef", *names.values()])
    builder.setupCharacterMap(names)
    builder.setupGlyf({".notdef": TTGlyphPen(None).glyph(), **{names[code]: draw(rows[code]) for code in rows}})
    outlines = builder.font["glyf"]
    builder.setupHorizontalMetrics({name: (width * PIXEL, getattr(outlines[name], "xMin", 0))
                                    for name in outlines.keys()})
    builder.setupHorizontalHeader(ascent=7 * PIXEL, descent=-PIXEL)
    builder.setupNameTable({
        "familyName": family,
        "styleName": style,
        "copyright": copyright,
        "licenseDescription": license[1],
        "licenseInfoURL": license[2],
        "vendorURL": SITE,
    })
    builder.setupOS2(sTypoAscender=7 * PIXEL, sTypoDescender=-PIXEL, sTypoLineGap=0, usWinAscent=7 * PIXEL,
                     usWinDescent=PIXEL, usWeightClass=700 if is_bold else 400,
                     fsSelection=(0x20 if is_bold else 0) | (0x01 if is_italic else 0) or 0x40)
    builder.updateHead(macStyle=(1 if is_bold else 0) | (2 if is_italic else 0))
    builder.setupPost(isFixedPitch=1)
    builder.save(f"{path}.ttf")
    builder.font.flavor = "woff2"
    builder.save(f"{path}.woff2")


def bdf(path, family, rows, width, style, copyright, license):
    """The font as BDF. A glyph's bitmap is 16 pixels wide and starts 8 left of its cell, where an italic's
    overhanging pixel is."""
    weight, slant = "Bold" if "Bold" in style else "Medium", "I" if "Italic" in style else "R"
    xlfd = f"-PixelMatter-{family}-{weight}-{slant}-Normal--8-80-75-75-C-{width * 10}-ISO10646-1"
    lines = ["STARTFONT 2.1", f"FONT {xlfd}", "SIZE 8 75 75", "FONTBOUNDINGBOX 16 8 -8 -1",
             "STARTPROPERTIES 8", f'FAMILY_NAME "{family}"', f'WEIGHT_NAME "{weight}"', f'SLANT "{slant}"',
             "PIXEL_SIZE 8", "FONT_ASCENT 7", "FONT_DESCENT 1", f'COPYRIGHT "{copyright}"',
             f'NOTICE "{license[1]}, {license[2]}"', "ENDPROPERTIES", f"CHARS {len(rows)}"]
    for code in sorted(rows):
        lines += [f"STARTCHAR uni{code:04X}", f"ENCODING {code}", f"SWIDTH {width * 125} 0", f"DWIDTH {width} 0",
                  "BBX 16 8 -8 -1", "BITMAP", *(f"{byte:04X}" for byte in rows[code]), "ENDCHAR"]
    Path(path).write_text("\n".join([*lines, "ENDFONT", ""]))


def raw(folder, file, title, rows, width, license):
    """The face as eight bytes a glyph, a row a byte from the top with its high bit leftmost, and the same as a C
    header: `<file>.sheet` in the sheet's order, which sheet.txt lists, and `<file>.<code page>` with the code
    page's 256 characters. A character that the face or the code page lacks is blank."""
    folder.mkdir(exist_ok=True)
    orders = {"sheet": ("the sheet's order, in sheet.txt", SHEET)}
    for codec, label in CODEPAGES.items():
        orders[codec] = (label, [ord(bytes([i]).decode(codec, "replace")) for i in range(256)])
    for name, (label, codes) in orders.items():
        glyphs = [rows.get(code, [0] * 8) for code in codes]
        (folder / f"{file}.{name}.bin").write_bytes(bytes(byte for glyph in glyphs for byte in glyph))
        array = f"{file}_{name}".replace("-", "_")
        lines = [f"/* {title}, {label}: {len(codes)} glyphs of 8 rows from the top. A row's high bit is its leftmost",
                 f"   pixel, and a glyph's cell is {width} pixels wide. From Polyglot 8-bit, {SITE}",
                 f"   {license[1]}, {license[2]} */",
                 f"static const unsigned char {array}[{len(codes)}][8] = {{"]
        for i, (code, glyph) in enumerate(zip(codes, glyphs)):
            shown = chr(code) if code in rows and code not in SPACES and chr(code) != "\\" else ""
            lines.append(f"    {{{', '.join(f'0x{byte:02X}' for byte in glyph)}}}, /* {i:3} U+{code:04X} {shown} */")
        (folder / f"{file}.{name}.h").write_text("\n".join([*lines, "};", ""]))


def sheet_header():
    """sheet.h: the sheet's code points in its order, and a function from a code point to its glyph in a
    `.sheet.h` array. ASCII and Cyrillic's first block are in the sheet as Unicode has them."""
    cyrillic = SHEET.index(0x400)
    assert SHEET[:95] == [*range(0x20, 0x7F)] and SHEET[cyrillic:cyrillic + 96] == [*range(0x400, 0x460)]
    assert len(set(SHEET)) == len(SHEET)
    rows = [", ".join(f"0x{code:04X}" for code in SHEET[i:i + 16]) for i in range(0, len(SHEET), 16)]
    (ROOT / "sheet.h").write_text(f"""/* The order of the glyphs in Polyglot 8-bit's `raw/<face>.sheet.h` arrays and `.sheet.bin` files, which is the
   same for every font. From {SITE}. build.py writes this file. MIT License. */
#ifndef POLYGLOT_SHEET_H
#define POLYGLOT_SHEET_H

#define POLYGLOT_GLYPHS {len(SHEET)}

/* Each glyph's Unicode code point. */
static const unsigned short polyglot_sheet[POLYGLOT_GLYPHS] = {{
    {(",\n    ").join(rows)},
}};

/* The glyph of a code point, or -1 when the fonts lack it. */
static inline int polyglot_glyph(unsigned code)
{{
    int i;
    if (code >= 0x20 && code < 0x7F)
        return (int)code - 0x20;
    if (code >= 0x400 && code < 0x460)
        return {cyrillic} + (int)code - 0x400;
    for (i = 95; i < POLYGLOT_GLYPHS; i++)
        if (polyglot_sheet[i] == code)
            return i;
    return -1;
}}

#endif
""")


def coverage(codes):
    """COVERAGE.md: for each code page, how many of its printable characters the fonts have, and which they lack."""
    lines = ["# The code pages' coverage", "",
             "`build.py` writes this file. Each font's `raw` folder has its upright faces in these code pages, as "
             "`<face>.<codec>.bin` and `.h`. A character the fonts lack is blank there.", "",
             "| Codec | Code page | Characters | Lacking |", "| --- | --- | ---: | --- |"]
    for codec, label in CODEPAGES.items():
        printable = [char for i in range(256) if (char := bytes([i]).decode(codec, "replace")) != "�"
                     and unicodedata.category(char)[0] != "C"]
        lacking = [char for char in printable if ord(char) not in codes]
        lines.append(f"| `{codec}` | {label} | {len(printable) - len(lacking)} of {len(printable)} "
                     f"| {' '.join(lacking).replace('|', '&#124;')} |")
    (ROOT / "COVERAGE.md").write_text("\n".join(lines) + "\n")


def page(fonts, code):
    """The page in a language of TEXTS from page.html: a section for each font with its machine's screen and its
    files, and the languages' samples. fonts.css, which every page has with page.css and page.js, has the faces. English's is index.html, and another's is in the folder of
    its code, from where the fonts' files are a folder up. Its screens start in its own language, where the fonts
    have it, and English's in the first."""
    t, root = TEXTS[code], "" if code == "en" else "../"
    name = lambda language: t["names"].get(language, language)
    address = lambda other: SITE + ("" if other == "en" else other + "/")
    faces, sections = [], []
    first = next((language for language, (lang, *_) in LANGUAGES.items() if lang == code and code != "en"),
                 next(iter(LANGUAGES)))
    for file, family, width, styles, license, names in fonts:
        for style, face in zip(styles, names):
            weight = "font-weight: bold; " if "Bold" in style else ""
            slant = "font-style: italic; " if "Italic" in style else ""
            faces.append(f'@font-face {{ font-family: "{family}"; {weight}{slant}font-display: block; '
                         f'src: url({file}/{face}.woff2) format("woff2"); }}')
        upright = [(style, face) for style, face in zip(styles, names) if "Italic" not in style]
        sheets = "".join(
            f'<a href="{root}{file}/{face}.png"><img src="{root}{file}/{face}.png" width="{32 * width}" height="320" '
            f'loading="lazy" alt="{t["sheet"].format(family=family, style=t["styles"][style])}"></a>'
            for style, face in upright if (ROOT / file / f"{face}.png").exists())
        rows = "".join(
            f'<tr><th>{t["styles"][style]}</th><td>'
            + " ".join(f'<a href="{root}{file}/{face}.{kind}" download>{kind.upper()}</a>'
                       for kind in ("woff2", "ttf", "bdf"))
            + ("" if "Italic" in style else f' <a href="{root}{file}/{face}.png" download>PNG</a>'
               if (ROOT / file / f"{face}.png").exists() else "")
            + ("" if "Italic" in style else f' <a href="{REPO}/tree/main/{file}/raw">{t["raw_name"]}</a>')
            + "</td></tr>" for style, face in zip(styles, names))
        columns, lines, size, machine = SCREENS[file]
        sections.append(f"""
<section class="font" id="{file}" style="font-family: '{family}', monospace">
  <h2>{t["heading"].format(family=family)}</h2>
  <p class="about">{t["about"][file]}</p>
  <figure>
    <p class="keys">{f' <button class="bold" aria-pressed="false">{t["bold"]}</button>'
                     if {"Regular", "Bold"} <= set(styles) else ""}{
                     f' <button class="italic" aria-pressed="false">{t["italic"]}</button>'
                     if "Italic" in styles else ""} <button class="reset">{t["reset"]}</button></p>
    <div class="case {file}" style="--cols: {columns}; --rows: {lines}; --cw: {width}; --mul: {size}">
      <div class="screen"><div class="glass"><div class="text" contenteditable="plaintext-only" spellcheck="false" lang="{
          LANGUAGES[first][0]}">{html.escape(specimen(first))}</div>{machine}</div></div>
    </div>
    <figcaption>{t["screen"][file]}.<br>{t["type"]}</figcaption>
  </figure>
  <div class="sheets">{sheets}</div>
  <table class="files">{rows}</table>
  <p class="license">{t["cell"].format(width=width)} · {
      t["faces"].format(number=len(styles)) if len(styles) > 1 else t["face"]} · {t["license"]}: <a href="{
      root}{file}/LICENSE.txt">{license[0]}</a></p>
</section>""")
    samples = "".join(f'<dt>{name(language)}</dt><dd lang="{lang}"><strong>{html.escape(NATIVE[language])}</strong>'
                      f'<br>{html.escape(text)}</dd>'
                      for language, (lang, text, *_) in LANGUAGES.items())
    options = "".join(f'<option value="{lang}">{name(language)}</option>'
                      for language, (lang, *_) in LANGUAGES.items())
    specimens = json.dumps({lang: specimen(language) for language, (lang, *_) in LANGUAGES.items()},
                           ensure_ascii=False)
    alternates = "\n".join(f'<link rel="alternate" hreflang="{other}" href="{address(page)}">'
                           for other, page in [*zip(TEXTS, TEXTS), ("x-default", "en")])
    langs = "".join(f'<strong lang="{other}" aria-current="page">{TEXTS[other]["name"]}</strong>' if other == code
                    else f'<a href="{root}{"" if other == "en" else other + "/"}" lang="{other}" hreflang="{other}">'
                         f'{TEXTS[other]["name"]}</a>' for other in TEXTS)
    text = (ROOT / "page.html").read_text()
    (ROOT / "fonts.css").write_text("/* Polyglot 8-bit's faces, which build.py makes. */\n" + "\n".join(faces) + "\n")
    for mark, value in {"<!--fonts-->": "".join(sections),
                        "<!--samples-->": samples, "<!--options-->": options, "/*specimens*/": specimens,
                        "<!--alternates-->": alternates, "<!--langs-->": langs,
                        "<!--nav-->": "".join(f"""<a href="#{file}" style="font-family: '{family}', monospace">{family}</a>"""
                                              for file, family, *_ in fonts)}.items():
        assert mark in text, f"page.html must have {mark}"
        text = text.replace(mark, value)
    values = {"count": len(SHEET), "also": ", ".join(ALSO), "repo": REPO,
              "codepages": ", ".join(label.split(",")[0] for label in CODEPAGES.values())}
    made = {"lang": code, "url": address(code), "root": root}
    text = re.sub(r"\{\{(\w+)\}\}", lambda key: made[key[1]] if key[1] in made else t[key[1]].format(**values), text)
    folder = ROOT / ("" if code == "en" else code)
    folder.mkdir(exist_ok=True)
    (folder / "index.html").write_text(text)


def main():
    fonts = []
    for file, family, width, styles, thicken, copyright, license in FAMILIES:
        folder = ROOT / file
        upright = {"Regular": sheet(folder / f"{file}.png", width)}
        upright["Bold"] = upright["Regular"]
        if thicken:
            upright["Bold"] = ({code: thicken(rows) for code, rows in upright["Regular"].items()}
                               | sheet(folder / f"{file}-bold.png", width))
        assert set(upright["Regular"]) == set(SHEET), f"{file}'s sheet must have every character"
        names = []
        for style in styles:
            glyphs = upright["Bold" if "Bold" in style else "Regular"]
            if "Italic" in style:
                glyphs = {code: italic(rows) for code, rows in glyphs.items()}
            name = file + ("" if style == styles[0] else "-" + style.lower().replace(" ", "-"))
            names.append(name)
            notice = f"{copyright}. {EXTENDED}"
            outline_fonts(folder / name, family, glyphs, width, style, notice, license)
            bdf(folder / f"{name}.bdf", family, glyphs, width, style, notice, license)
            if "Italic" not in style:
                raw(folder / "raw", name, f"{family} {style}", glyphs, width, license)
        specimen_image(folder / "specimen.png", family, upright[styles[0]], width, file)
        if file == "zx-spectrum-6x8":
            favicon(upright["Bold"][ord("P")])
        fonts.append((file, family, width, styles, license, names))
    assert set(NATIVE) == set(LANGUAGES)
    for text in [*map(specimen, LANGUAGES), *ALSO.values(), *NATIVE.values()]:
        assert set(map(ord, text)) <= {10, *SHEET}, f"the sheet lacks {set(text) - set(map(chr, SHEET))}"
    (ROOT / "sheet.txt").write_text("".join(f"{i}\tU+{code:04X}\t{chr(code)}\n" for i, code in enumerate(SHEET)))
    sheet_header()
    coverage(set(SHEET))
    for code, texts in TEXTS.items():
        assert texts.keys() == TEXTS["en"].keys(), f"{code}'s texts must have English's keys"
        for key in ("styles", "about", "screen"):
            assert texts[key].keys() == TEXTS["en"][key].keys(), f"{code}'s {key} must have English's keys"
        assert code == "en" or texts["names"].keys() == LANGUAGES.keys(), f"{code} must name every language"
        page(fonts, code)


if __name__ == "__main__":
    main()
