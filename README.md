# Polyglot 8-bit

Classic 8-bit fonts that speak more languages: the typefaces of the ZX Spectrum, MSX, Cambridge Z88, PICO-8 and
TIC-80 with **Cyrillic and extended Latin** glyphs in each font's own hand. Every font has the same 320 characters,
for Russian, Ukrainian, Belarusian, Bulgarian, Serbian, Macedonian, Kazakh, Tatar, Uzbek, Polish, Turkish and Western
European languages.

See and try them at [pixelmatter.org/fonts](https://pixelmatter.org/fonts/).

## The fonts

| Folder            | Family          | Cell | Faces                              | License          |
| ----------------- | --------------- | ---- | ---------------------------------- | ---------------- |
| `zx-spectrum`     | ZX Spectrum     | 8×8  | Regular, Bold, Italic, Bold Italic | GPL-3.0-or-later |
| `zx-spectrum-6x8` | ZX Spectrum 6x8 | 6×8  | Regular, Bold, Italic, Bold Italic | GPL-3.0-or-later |
| `msx`             | MSX             | 6×8  | Regular                            | GPL-3.0-or-later |
| `cambridge-z88`   | Cambridge Z88   | 6×8  | Bold                               | GPL-3.0-or-later |
| `pico-8`          | PICO-8          | 4×8  | Regular                            | CC0-1.0          |
| `tic-80`          | TIC-80          | 6×8  | Bold                               | MIT              |

Each font keeps the license of the typeface it extends: [LICENSE.md](LICENSE.md) names the sources.

Each font in its machine's colors, with its pixels enlarged:

![ZX Spectrum font with Cyrillic and extended Latin](zx-spectrum/specimen.png)

![ZX Spectrum 6x8 font with Cyrillic and extended Latin](zx-spectrum-6x8/specimen.png)

![MSX font with Cyrillic and extended Latin](msx/specimen.png)

![Cambridge Z88 font with Cyrillic and extended Latin](cambridge-z88/specimen.png)

![PICO-8 font with Cyrillic and extended Latin](pico-8/specimen.png)

![TIC-80 font with Cyrillic and extended Latin](tic-80/specimen.png)

Each font's whole set is its sheet: [ZX Spectrum](zx-spectrum/zx-spectrum.png), [ZX Spectrum 6x8](zx-spectrum-6x8/zx-spectrum-6x8.png), [MSX](msx/msx.png), [Cambridge Z88](cambridge-z88/cambridge-z88.png), [PICO-8](pico-8/pico-8.png), [TIC-80](tic-80/tic-80.png), and the ZX Spectrum's bolds, [8×8](zx-spectrum/zx-spectrum-bold.png) and [6×8](zx-spectrum-6x8/zx-spectrum-6x8-bold.png).

## The formats

A font's folder has, for each face:

- `<face>.png`: the sheet the font is drawn in, for the upright faces that have one. [The sheets](#the-sheets) has
  its layout.
- `<face>.woff2`: the web font. Set it at a multiple of 8 px, so that its pixels stay square.
- `<face>.ttf`: TrueType with square outlines, an em of 8 pixels.
- `<face>.bdf`: the bitmap font, with every character by its Unicode code point.
- `raw/<face>.sheet.bin` and `.h`: the upright face as raw bitmaps, 8 bytes a glyph, a row a byte from the top with
  its high bit leftmost, in the sheet's order, which [sheet.txt](sheet.txt) lists. The `.h` is the same as a C array.
  The first 768 bytes of a ZX Spectrum `.sheet.bin` are a Spectrum character set, for `CHARS`.
  [sheet.h](sheet.h) has the order's code points and `polyglot_glyph()`, which gives a code point's glyph in such
  an array.
- `raw/<face>.<code page>.bin` and `.h`: the same with 256 glyphs in a code page's order, for each of the 21 code
  pages in [COVERAGE.md](COVERAGE.md), which says what the fonts lack of each: CP1251, KOI8-R, KOI8-U, CP866 and
  others. A character the fonts lack is blank.

An italic is the upright face with its top four rows a pixel right of its bottom four. It comes as WOFF2, TTF and BDF alone: it has no PNG sheet and no raw files, since it is made from the upright one's.

## The sheets

Each font is drawn in a PNG, a pixel for each of the font's. A dark pixel is set, and an empty cell is a character the
font lacks. The cells are 8 pixels high and as wide as the font's characters, 16 to a row, counted from 1. The table's
one empty cell, row 7's first, is the no-break space, which the font has as a blank.

|  Row | First  |   1   |   2   |   3   |   4   |   5   |   6   |   7   |   8   |   9   |  10   |  11   |  12   |  13   |  14   |  15   |  16   |
| ---: | ------ | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
|    1 | U+0020 | space |   !   |   "   |   #   |   $   |   %   |   &   |   '   |   (   |   )   |   *   |   +   |   ,   |   -   |   .   |   /   |
|    2 | U+0030 |   0   |   1   |   2   |   3   |   4   |   5   |   6   |   7   |   8   |   9   |   :   |   ;   |   <   |   =   |   >   |   ?   |
|    3 | U+0040 |   @   |   A   |   B   |   C   |   D   |   E   |   F   |   G   |   H   |   I   |   J   |   K   |   L   |   M   |   N   |   O   |
|    4 | U+0050 |   P   |   Q   |   R   |   S   |   T   |   U   |   V   |   W   |   X   |   Y   |   Z   |   [   |  \\   |   ]   |   ^   |   _   |
|    5 | U+0060 |   `   |   a   |   b   |   c   |   d   |   e   |   f   |   g   |   h   |   i   |   j   |   k   |   l   |   m   |   n   |   o   |
|    6 | U+0070 |   p   |   q   |   r   |   s   |   t   |   u   |   v   |   w   |   x   |   y   |   z   |   {   |  \|   |   }   |   ~   |   ©   |
|    7 | U+00A0 |       |   ¡   |   ¿   |   £   |   €   |   ¥   |   °   |   §   |   ·   |   ×   |   Č   |   č   |   Š   |   š   |   Ž   |   ž   |
|    8 | U+0104 |   Ą   |   ą   |   Ć   |   ć   |   Ę   |   ę   |   Ł   |   ł   |   Ń   |   ń   |   Ś   |   ś   |   Ź   |   ź   |   Ż   |   ż   |
|    9 | U+00C0 |   À   |   Á   |   Â   |   Ã   |   Ä   |   Å   |   Æ   |   Ç   |   È   |   É   |   Ê   |   Ë   |   Ì   |   Í   |   Î   |   Ï   |
|   10 | U+0110 |   Đ   |   Ñ   |   Ò   |   Ó   |   Ô   |   Õ   |   Ö   |   İ   |   Ø   |   Ù   |   Ú   |   Û   |   Ü   |   Ğ   |   Ş   |   ß   |
|   11 | U+00E0 |   à   |   á   |   â   |   ã   |   ä   |   å   |   æ   |   ç   |   è   |   é   |   ê   |   ë   |   ì   |   í   |   î   |   ï   |
|   12 | U+0111 |   đ   |   ñ   |   ò   |   ó   |   ô   |   õ   |   ö   |   ı   |   ø   |   ù   |   ú   |   û   |   ü   |   ğ   |   ş   |   ÿ   |
|   13 | U+0400 |   Ѐ   |   Ё   |   Ђ   |   Ѓ   |   Є   |   Ѕ   |   І   |   Ї   |   Ј   |   Љ   |   Њ   |   Ћ   |   Ќ   |   Ѝ   |   Ў   |   Џ   |
|   14 | U+0410 |   А   |   Б   |   В   |   Г   |   Д   |   Е   |   Ж   |   З   |   И   |   Й   |   К   |   Л   |   М   |   Н   |   О   |   П   |
|   15 | U+0420 |   Р   |   С   |   Т   |   У   |   Ф   |   Х   |   Ц   |   Ч   |   Ш   |   Щ   |   Ъ   |   Ы   |   Ь   |   Э   |   Ю   |   Я   |
|   16 | U+0430 |   а   |   б   |   в   |   г   |   д   |   е   |   ж   |   з   |   и   |   й   |   к   |   л   |   м   |   н   |   о   |   п   |
|   17 | U+0440 |   р   |   с   |   т   |   у   |   ф   |   х   |   ц   |   ч   |   ш   |   щ   |   ъ   |   ы   |   ь   |   э   |   ю   |   я   |
|   18 | U+0450 |   ѐ   |   ё   |   ђ   |   ѓ   |   є   |   ѕ   |   і   |   ї   |   ј   |   љ   |   њ   |   ћ   |   ќ   |   ѝ   |   ў   |   џ   |
|   19 | U+0490 |   Ґ   |   ґ   |   Ғ   |   ғ   |   Қ   |   қ   |   Ң   |   ң   |   Ү   |   ү   |   Ұ   |   ұ   |   Һ   |   һ   |   Ә   |   ә   |
|   20 | U+04E8 |   Ө   |   ө   |   —   |   «   |   »   |   ‘   |   ’   |   “   |   ”   |   „   |   …   |   №   |   Җ   |   җ   |   Ҳ   |   ҳ   |


Rows 1 to 6 are ASCII, with © in the cell after ~, where the ZX Spectrum has it. Row 7 has the signs of Latin-1 that text needs, with the euro sign beside £ and ¥, then Č č, Š š and Ž ž of Serbian's Latin alphabet, and row 8 Polish's letters. Rows 9 to 12 are Latin-1's letters, capitals above their small letters, with Serbian's Đ đ where Latin-1 has Ð ð, and Turkish's İ ı, Ğ ğ and Ş ş where it has × ÷, Ý ý and Þ þ. Rows 13 to 18 are Cyrillic from its first row. Rows 19 and 20 have the letters of Ukrainian, Kazakh, Tatar and Uzbek past them, and the dash, quotes, ellipsis and numero sign of Russian text.

The sheets leave out what text seldom needs: Latin-1's ¢ ¤ ¦ ¨ ª ¬ ® ¯ ± ² ³ ´ µ ¶ ¸ ¹ º ¼ ½ ¾ and ÷, Icelandic's Ð ð Ý ý Þ þ, the soft hyphen, the en dash and the low quote ‚.

The ZX Spectrum's sheets have the Spectrum's ↑ in ^'s cell, as the Spectrum prints it. PICO-8's font has no small letters, so its sheet has small capitals in a to z's cells: PICO-8 itself shows them the other way round, a small letter as a capital. The baseline is under a cell's seventh row, and its eighth is for descenders.

A font with a regular and a bold has a second sheet for the bold, `<file>-bold.png`, in the same layout, and a character missing from it is the regular's glyph widened. The Cambridge Z88's sheet is the bold of its ROM's normal, bold and tiny fonts, and TIC-80's is bold as its font is, and MSX's and PICO-8's have no bold.


Of the Cambridge Z88's and TIC-80's fonts the pack has ASCII alone, and the rest of their sheets is made from it by one rule. A letter that looks like a Latin one is the font's own, and a small letter shaped like its capital is that capital with rows removed. Any other letter is the ZX Spectrum 6x8 bold's, moved to the font's columns, with rows added or removed to the font's heights. A letter with a mark is its base under the font's own mark, and a Z88 capital under a mark has five of its seven rows. PICO-8's Cyrillic is drawn by hand in its three columns: a capital has five rows, and a small letter is a small capital of four, as its Latin has, and a letter that looks like a Latin one is PICO-8's own. The widest glyphs, such as Ю, Љ, Æ and €, take the cell's fourth column and touch the one after them.

## Building

`uv run build.py` makes every other file from the sheets after an edit, and the page from `page.html` and the texts
in `texts.py`, with the styles in `page.css`, the script in `page.js` and the faces in `fonts.css`, which it makes:
`index.html` in English, and `ru/`, `pl/` and `de/` with it in Russian, Polish and German. A new
language of the page is a new entry in `texts.py`.
It needs [uv](https://docs.astral.sh/uv/), which fetches fontTools, Brotli and Pillow. It fails when a sheet lacks a
character or a language's sample on the page has one the sheets lack.

The page at pixelmatter.org/fonts is this repository's files:

```sh
rsync -a --delete --exclude .git --exclude .gitignore --exclude '*.af' --exclude '*.py' --exclude __pycache__ \
  --exclude page.html --exclude '*.md' ./ ../sites/Pixel-Matter.github.io/fonts/
```

## See also

- [zxfnt](https://github.com/olecve/zxfnt): pixel fonts for the web on 8×8 and 8×10 grids, with many languages.
- [hoard-of-bitfonts](https://github.com/robhagemans/hoard-of-bitfonts): a large collection of bitmap fonts of
  historic machines.
