"""What the pack's page says, in each language it is published in: build.py makes a page for each from page.html,
the English one at the site's `fonts/` and another at `fonts/<code>/`. page.html has a text's key in double braces.
A text may name {count}, the number of a font's characters, {also} and {codepages}, lists that build.py makes, and
{repo}. Every language has every key of English's, which build.py checks, and only letters the fonts have."""

TEXTS = {
    "en": {
        "name": "English",
        "locale": "en_US",
        "title": "Polyglot 8-bit: ZX Spectrum, MSX, Z88, PICO-8 and TIC-80 fonts with Cyrillic and extended Latin",
        "description": "Free pixel fonts of the ZX Spectrum, MSX, Cambridge Z88, PICO-8 and TIC-80 with Cyrillic and "
                       "extended Latin glyphs: Russian, Ukrainian, Kazakh, Polish, Turkish and more. PNG sheets, "
                       "WOFF2, TTF, BDF and raw 8×8 bitmaps in CP1251, KOI8-R, CP866 and other code pages.",
        "og_title": "Polyglot 8-bit: classic 8-bit fonts with Cyrillic and extended Latin",
        "og_description": "ZX Spectrum, MSX, Cambridge Z88, PICO-8 and TIC-80 fonts that speak more languages. PNG, "
                          "WOFF2, TTF, BDF and raw 8×8 bitmaps.",
        "ld_description": "Pixel fonts of the ZX Spectrum, MSX, Cambridge Z88, PICO-8 and TIC-80 with Cyrillic and "
                          "extended Latin glyphs, as PNG sheets, WOFF2, TTF, BDF and raw 8×8 bitmaps.",
        "keywords": "ZX Spectrum font, MSX font, PICO-8 font, TIC-80 font, Cambridge Z88 font, Cyrillic pixel font, "
                    "bitmap font, 8x8 font, CP1251, KOI8-R, CP866",
        "page_languages": "This page in another language",
        "tagline": "Classic 8-bit fonts that speak more languages",
        "history": "The typefaces of the ZX Spectrum, MSX and Cambridge Z88 came with ASCII, a few block graphics "
                   "and almost nothing else. So the makers of the ZX Spectrum's clones in the USSR, and later in "
                   "the countries after it, sometimes put Cyrillic into the fonts themselves, and skilled users "
                   "often drew fonts with the letters of their own language.",
        "lead": "This is a set of pixel fonts with <strong>Cyrillic and extended Latin</strong> glyphs in each "
                "font's own hand: {count} characters for Russian, Ukrainian, Belarusian, Kazakh, Tatar, Uzbek, "
                "Polish, Turkish, Serbian and Western European languages. Free to use, as PNG sheets, web fonts, "
                "TrueType, BDF and raw bitmaps.",
        "source": "Source on GitHub",
        "download": "Download everything (ZIP)",
        "fonts": "Fonts",
        "languages": "Languages",
        "formats": "Formats",
        "language": "Language",
        "size": "Size",
        "intro": "Each font is on its own machine's screen. Pick a language above, or click a screen and type your "
                 "own text there.",
        "languages_note": "Every font has the same {count} characters, so each covers the same languages. The "
                          "letters of {also} are there too.",
        "not_covered": "Not covered: Czech, Slovak, Hungarian, Romanian, Icelandic, Baltic languages, Greek, and "
                       "French's œ. The <a href=\"{repo}#the-sheets\">README</a> has the whole character table.",
        "png": "The sheet each font is drawn in and built from: a pixel for a pixel, 16 characters to a row, cells 8 "
               "pixels high. Edit it in any pixel editor, or slice it for a game's sprite font.",
        "woff2": "Web fonts. Set them at a multiple of 8 px to keep the pixels square.",
        "ttf": "TrueType with square outlines, for desktop apps, editors and game engines.",
        "bdf": "The open bitmap font format, for X11, embedded display libraries and bitmap font tools.",
        "raw_name": "BIN and C",
        "raw": "Raw bitmaps for retro and embedded code: 8 bytes a glyph, a row a byte from the top, the high bit "
               "leftmost. Each upright face comes in the sheet's order and as 256 glyphs in each of these code "
               "pages: {codepages}. The first 768 bytes of a ZX Spectrum <code>.sheet.bin</code> are a Spectrum "
               "character set, ready for <code>CHARS</code>. <a href=\"{repo}/blob/main/COVERAGE.md\">What each "
               "code page lacks</a>.",
        "italics": "The ZX Spectrum fonts' italics come as WOFF2, TTF and BDF alone. An italic is its upright face "
                   "with the top four rows a pixel to the right, so it has no PNG sheet and no BIN or C files: make "
                   "it from the upright ones.",
        "license": "License",
        "license_note": "Each font keeps the license of the typeface it extends, and its added glyphs have the same "
                        "one: the ZX Spectrum, MSX and Cambridge Z88 fonts are GPL-3.0-or-later, PICO-8's is CC0-1.0 "
                        "and TIC-80's is MIT. Each font's folder has its license's text. The build script is MIT.",
        "footer": "Polyglot 8-bit by <a href=\"https://pixelmatter.org/\">Pixel Matter</a>.",
        "heading": "{family} font with Cyrillic and extended Latin",
        "bold": "Bold",
        "italic": "Italic",
        "reset": "Reset text",
        "type": "Click the screen to type your own text.",
        "cell": "{width}×8 cell",
        "face": "1 face",
        "faces": "{number} faces",
        "sheet": "{family} {style} font: PNG sheet of its extended Latin and Cyrillic glyphs",
        "styles": {"Regular": "Regular", "Bold": "Bold", "Italic": "Italic", "Bold Italic": "Bold Italic"},
        "about": {
            "zx-spectrum": "The Sinclair ZX Spectrum's ROM typeface, 8×8. The Cyrillic and the accented Latin are "
                           "drawn by hand, with a bold sheet of their own.",
            "zx-spectrum-6x8": "The Spectrum's typeface redrawn by hand into a 6×8 cell, for 42 columns on its "
                               "screen instead of 32.",
            "msx": "The MSX computers' 6×8 typeface, with the Cyrillic of the Russian MSX and the letters it lacked.",
            "cambridge-z88": "The bold of the three 6×8 typefaces in the Cambridge Z88 portable's ROM, which the Z88 "
                             "has beside the thin one of its text. Its ASCII is the ROM's, and the rest is made in "
                             "its heights and weight.",
            "pico-8": "The PICO-8 fantasy console's 4×6 font, with Cyrillic drawn by hand in its three columns and "
                      "small capitals for lowercase.",
            "tic-80": "The TIC-80 fantasy computer's 6×8 font, which had ASCII alone, with extended Latin and "
                      "Cyrillic.",
        },
        "screen": {
            "zx-spectrum": "ZX Spectrum, 256×192: 32 columns",
            "zx-spectrum-6x8": "ZX Spectrum, 256×192: 42 columns of 6 pixels",
            "msx": "MSX, SCREEN 0: 40 columns",
            "cambridge-z88": "Cambridge Z88's LCD: 8 of its lines, as wide as the page",
            "pico-8": "PICO-8, 128×128: 32 columns",
            "tic-80": "TIC-80, 240×136: 40 columns",
        },
        "names": {},
    },
    "ru": {
        "name": "Русский",
        "locale": "ru_RU",
        "title": "Polyglot 8-bit: шрифты ZX Spectrum, MSX, Z88, PICO-8 и TIC-80 с кириллицей",
        "description": "Бесплатные пиксельные шрифты ZX Spectrum, MSX, Cambridge Z88, PICO-8 и TIC-80 с кириллицей и "
                       "расширенной латиницей: русский, украинский, казахский, польский, турецкий и другие языки. "
                       "Листы PNG, WOFF2, TTF, BDF и сырые битмапы 8×8 в CP1251, КОИ-8, CP866 и других кодировках.",
        "og_title": "Polyglot 8-bit: классические 8-битные шрифты с кириллицей",
        "og_description": "Шрифты ZX Spectrum, MSX, Cambridge Z88, PICO-8 и TIC-80, которые знают много языков. "
                          "PNG, WOFF2, TTF, BDF и сырые битмапы 8×8.",
        "ld_description": "Пиксельные шрифты ZX Spectrum, MSX, Cambridge Z88, PICO-8 и TIC-80 с кириллицей и "
                          "расширенной латиницей: листы PNG, WOFF2, TTF, BDF и сырые битмапы 8×8.",
        "keywords": "русифицированный шрифт ZX Spectrum, шрифт Спектрума с кириллицей, шрифт MSX, шрифт PICO-8, шрифт "
                    "TIC-80, шрифт Cambridge Z88, пиксельный шрифт с кириллицей, растровый шрифт, русифицированный "
                    "шрифт, шрифт 8x8, CP1251, КОИ-8, CP866",
        "page_languages": "Эта страница на другом языке",
        "tagline": "Классические 8-битные шрифты, которые знают много языков",
        "history": "В шрифтах ZX Spectrum, MSX и Cambridge Z88 был ASCII, немного псевдографики и больше почти "
                   "ничего. Поэтому, например, производители клонов ZX Spectrum в СССР, а позже в странах бывшего "
                   "СССР, иногда кириллизировали шрифты самостоятельно. Умелые пользователи нередко и сами создавали "
                   "русифицированные шрифты или шрифты с глифами своего языка.",
        "lead": "Здесь же представлен набор пиксельных шрифтов с <strong>кириллицей и расширенной "
                "латиницей</strong>, нарисованными в манере каждого шрифта: {count} знаков для русского, "
                "украинского, белорусского, казахского, татарского, узбекского, польского, турецкого, сербского и "
                "западноевропейских языков. Бесплатно: листы PNG, веб-шрифты, TrueType, BDF и сырые битмапы.",
        "source": "Исходники на GitHub",
        "download": "Скачать всё (ZIP)",
        "fonts": "Шрифты",
        "languages": "Языки",
        "formats": "Форматы",
        "language": "Язык",
        "size": "Размер",
        "intro": "Каждый шрифт показан на экране своей машины. Выберите язык выше или щёлкните по экрану и наберите "
                 "свой текст.",
        "languages_note": "Во всех шрифтах одни и те же {count} знаков, поэтому все они покрывают одни и те же "
                          "языки. Есть и буквы киргизского, монгольского, итальянского, нидерландского, финского, "
                          "эстонского, албанского и каталанского.",
        "not_covered": "Не покрыты: чешский, словацкий, венгерский, румынский, исландский, балтийские языки, "
                       "греческий и французская œ. Вся таблица знаков есть в <a href=\"{repo}#the-sheets\">README</a>.",
        "png": "Лист, в котором нарисован шрифт и из которого он собран: пиксель в пиксель, 16 знаков в ряду, ячейки "
               "высотой 8 пикселей. Его можно править в любом пиксельном редакторе или нарезать на спрайтовый шрифт "
               "для игры.",
        "woff2": "Веб-шрифты. Задавайте размер, кратный 8 px, чтобы пиксели оставались квадратными.",
        "ttf": "TrueType с квадратными контурами: для десктопных программ, редакторов и игровых движков.",
        "bdf": "Открытый формат растровых шрифтов: для X11, библиотек embedded-дисплеев и редакторов растровых "
               "шрифтов.",
        "raw_name": "BIN и C",
        "raw": "Сырые битмапы для ретро- и embedded-кода: 8 байт на знак, байт на строку сверху вниз, старший "
               "бит слева. Каждое прямое начертание есть в порядке листа и по 256 знаков в каждой из кодировок: "
               "{codepages}. Первые 768 байт файла <code>.sheet.bin</code> шрифта ZX Spectrum — это знакогенератор "
               "Спектрума, готовый для использования с <code>CHARS</code>. <a href=\"{repo}/blob/main/COVERAGE.md\">Чего не хватает "
               "в каждой кодировке</a>.",
        "italics": "Курсивы шрифтов ZX Spectrum есть только в WOFF2, TTF и BDF. Курсив — это прямое начертание, у "
                   "которого четыре верхние строки сдвинуты на пиксель вправо, поэтому у него нет ни листа PNG, ни "
                   "файлов BIN и C: его легко получить из прямого.",
        "license": "Лицензия",
        "license_note": "Каждый шрифт сохраняет лицензию гарнитуры, которую он расширяет, и добавленные знаки "
                        "распространяются под ней же: шрифты ZX Spectrum, MSX и Cambridge Z88 — GPL-3.0-or-later, "
                        "PICO-8 — CC0-1.0, TIC-80 — MIT. Текст лицензии лежит в папке каждого шрифта. Скрипт сборки "
                        "— MIT.",
        "footer": "Polyglot 8-bit от <a href=\"https://pixelmatter.org/\">Pixel Matter</a>.",
        "heading": "Шрифт {family} с кириллицей и расширенной латиницей",
        "bold": "Жирный",
        "italic": "Курсив",
        "reset": "Вернуть текст",
        "type": "Щёлкните по экрану, чтобы набрать свой текст.",
        "cell": "ячейка {width}×8",
        "face": "1 начертание",
        "faces": "{number} начертания",
        "sheet": "Шрифт {family} {style}: лист PNG с расширенной латиницей и кириллицей",
        "styles": {"Regular": "Обычный", "Bold": "Жирный", "Italic": "Курсив", "Bold Italic": "Жирный курсив"},
        "about": {
            "zx-spectrum": "Шрифт из ПЗУ Sinclair ZX Spectrum, 8×8. Кириллица и латиница с диакритикой нарисованы "
                           "вручную, у жирного начертания свой лист.",
            "zx-spectrum-6x8": "Шрифт Спектрума, вручную перерисованный в ячейку 6×8: 42 столбца на его экране "
                               "вместо 32.",
            "msx": "Шрифт компьютеров MSX, 6×8, с кириллицей русского MSX и буквами, которых в нём не было.",
            "cambridge-z88": "Жирный из трёх шрифтов 6×8 в ПЗУ портативного Cambridge Z88: он есть там рядом с "
                             "тонким, которым Z88 выводит текст. ASCII взят из ПЗУ, остальное сделано в его "
                             "пропорциях и насыщенности.",
            "pico-8": "Шрифт 4×6 фэнтези-консоли PICO-8, с кириллицей, вручную нарисованной в его трёх столбцах, и "
                      "малыми прописными вместо строчных.",
            "tic-80": "Шрифт 6×8 фэнтези-компьютера TIC-80, в котором был только ASCII, с расширенной латиницей и "
                      "кириллицей.",
        },
        "screen": {
            "zx-spectrum": "ZX Spectrum, 256×192: 32 столбца",
            "zx-spectrum-6x8": "ZX Spectrum, 256×192: 42 столбца по 6 пикселей",
            "msx": "MSX, SCREEN 0: 40 столбцов",
            "cambridge-z88": "ЖК-экран Cambridge Z88: 8 его строк во всю ширину страницы",
            "pico-8": "PICO-8, 128×128: 32 столбца",
            "tic-80": "TIC-80, 240×136: 40 столбцов",
        },
        "names": {
            "Russian": "Русский", "Ukrainian": "Украинский", "Belarusian": "Белорусский", "Bulgarian": "Болгарский",
            "Serbian Cyrillic": "Сербский (кириллица)", "Macedonian": "Македонский", "Kazakh": "Казахский",
            "Tatar": "Татарский", "Uzbek": "Узбекский", "Polish": "Польский",
            "Serbian, Croatian, Bosnian and Slovene": "Сербский (лат.), хорватский, боснийский и словенский",
            "Turkish": "Турецкий", "German": "Немецкий", "French": "Французский", "Spanish": "Испанский",
            "Portuguese": "Португальский", "Swedish, Danish and Norwegian": "Шведский, датский и норвежский",
            "English": "Английский",
        },
    },
    "pl": {
        "name": "Polski",
        "locale": "pl_PL",
        "title": "Polyglot 8-bit: czcionki ZX Spectrum, MSX, Z88, PICO-8 i TIC-80 z polskimi znakami i cyrylicą",
        "description": "Darmowe czcionki pikselowe ZX Spectrum, MSX, Cambridge Z88, PICO-8 i TIC-80 z polskimi "
                       "znakami, rozszerzoną łaciną i cyrylicą: polski, rosyjski, ukraiński, turecki i inne języki. "
                       "Arkusze PNG, WOFF2, TTF, BDF i surowe bitmapy 8×8 w CP1250, ISO 8859-2, CP852 i innych "
                       "stronach kodowych.",
        "og_title": "Polyglot 8-bit: klasyczne czcionki 8-bitowe z polskimi znakami i cyrylicą",
        "og_description": "Czcionki ZX Spectrum, MSX, Cambridge Z88, PICO-8 i TIC-80, które znają wiele języków. "
                          "PNG, WOFF2, TTF, BDF i surowe bitmapy 8×8.",
        "ld_description": "Czcionki pikselowe ZX Spectrum, MSX, Cambridge Z88, PICO-8 i TIC-80 z polskimi znakami, "
                          "rozszerzoną łaciną i cyrylicą: arkusze PNG, WOFF2, TTF, BDF i surowe bitmapy 8×8.",
        "keywords": "spolszczona czcionka ZX Spectrum, czcionka ZX Spectrum z polskimi znakami, czcionka MSX, czcionka PICO-8, "
                    "czcionka TIC-80, czcionka Cambridge Z88, czcionka pikselowa, polskie znaki, font bitmapowy, font 8x8, CP1250, "
                    "ISO 8859-2, CP852",
        "page_languages": "Ta strona w innym języku",
        "tagline": "Klasyczne czcionki 8-bitowe, które znają wiele języków",
        "history": "Kroje pisma ZX Spectrum, MSX i Cambridge Z88 miały ASCII, trochę semigrafiki i prawie nic "
                   "więcej. W Polsce, gdzie obok Spectrum i Timexów były też zgodne z nimi Elwro 800 Junior i "
                   "Unipolbrit 2086, polskie znaki dorabiano więc samodzielnie: zdolni użytkownicy sami rysowali "
                   "spolszczone czcionki do edytorów tekstu, gier i własnych programów.",
        "lead": "Tutaj jest zestaw czcionek pikselowych z <strong>polskimi znakami, rozszerzoną łaciną i "
                "cyrylicą</strong>, narysowanymi w stylu każdej z nich: {count} znaków dla polskiego, rosyjskiego, "
                "ukraińskiego, białoruskiego, kazachskiego, tatarskiego, uzbeckiego, tureckiego, serbskiego i "
                "języków zachodnioeuropejskich. Za darmo: arkusze PNG, fonty internetowe, TrueType, BDF i surowe "
                "bitmapy.",
        "source": "Źródła na GitHubie",
        "download": "Pobierz wszystko (ZIP)",
        "fonts": "Czcionki",
        "languages": "Języki",
        "formats": "Formaty",
        "language": "Język",
        "size": "Rozmiar",
        "intro": "Każda czcionka jest pokazana na ekranie swojej maszyny. Wybierz język powyżej albo kliknij ekran i "
                 "wpisz własny tekst.",
        "languages_note": "Każda czcionka ma te same {count} znaków, więc wszystkie obsługują te same języki. Są też "
                          "litery kirgiskiego, mongolskiego, włoskiego, niderlandzkiego, fińskiego, estońskiego, "
                          "albańskiego i katalońskiego.",
        "not_covered": "Nieobsługiwane: czeski, słowacki, węgierski, rumuński, islandzki, języki bałtyckie, grecki "
                       "oraz francuskie œ. Całą tablicę znaków zawiera <a href=\"{repo}#the-sheets\">README</a>.",
        "png": "Arkusz, w którym czcionka jest narysowana i z którego jest budowana: piksel w piksel, 16 znaków w "
               "rzędzie, komórki o wysokości 8 pikseli. Można go edytować w dowolnym edytorze pikselowym albo pociąć "
               "na font sprite'owy do gry.",
        "woff2": "Fonty internetowe. Ustawiaj rozmiar będący wielokrotnością 8 px, żeby piksele pozostały kwadratowe.",
        "ttf": "TrueType z kwadratowymi konturami: do programów, edytorów i silników gier.",
        "bdf": "Otwarty format fontów bitmapowych: dla X11, bibliotek wyświetlaczy w systemach wbudowanych i narzędzi "
               "do fontów bitmapowych.",
        "raw_name": "BIN i C",
        "raw": "Surowe bitmapy do kodu retro i systemów wbudowanych: 8 bajtów na znak, bajt na wiersz od góry, "
               "najstarszy bit po lewej. Każda prosta odmiana jest w kolejności arkusza oraz jako 256 znaków w "
               "każdej z tych stron kodowych: {codepages}. Pierwsze 768 bajtów pliku <code>.sheet.bin</code> "
               "czcionki ZX Spectrum to zestaw znaków Spectrum, gotowy dla <code>CHARS</code>. "
               "<a href=\"{repo}/blob/main/COVERAGE.md\">Czego brakuje w każdej stronie kodowej</a>.",
        "italics": "Kursywy czcionek ZX Spectrum są tylko w WOFF2, TTF i BDF. Kursywa to prosta odmiana z czterema "
                   "górnymi wierszami przesuniętymi o piksel w prawo, więc nie ma arkusza PNG ani plików BIN i C: "
                   "łatwo ją zrobić z prostej.",
        "license": "Licencja",
        "license_note": "Każda czcionka zachowuje licencję kroju, który rozszerza, a dodane znaki mają tę samą: "
                        "czcionki ZX Spectrum, MSX i Cambridge Z88 są na GPL-3.0-or-later, PICO-8 na CC0-1.0, a "
                        "TIC-80 na MIT. Tekst licencji jest w folderze każdej czcionki. Skrypt budujący jest na MIT.",
        "footer": "Polyglot 8-bit, <a href=\"https://pixelmatter.org/\">Pixel Matter</a>.",
        "heading": "Czcionka {family} z polskimi znakami i cyrylicą",
        "bold": "Pogrubienie",
        "italic": "Kursywa",
        "reset": "Przywróć tekst",
        "type": "Kliknij ekran, żeby wpisać własny tekst.",
        "cell": "komórka {width}×8",
        "face": "1 odmiana",
        "faces": "{number} odmiany",
        "sheet": "Czcionka {family} {style}: arkusz PNG ze znakami rozszerzonej łaciny i cyrylicy",
        "styles": {"Regular": "Zwykła", "Bold": "Pogrubiona", "Italic": "Kursywa",
                   "Bold Italic": "Pogrubiona kursywa"},
        "about": {
            "zx-spectrum": "Krój z ROM-u Sinclair ZX Spectrum, 8×8. Cyrylica i łacina ze znakami diakrytycznymi są "
                           "narysowane ręcznie, a odmiana pogrubiona ma własny arkusz.",
            "zx-spectrum-6x8": "Krój Spectrum przerysowany ręcznie do komórki 6×8: 42 kolumny na jego ekranie "
                               "zamiast 32.",
            "msx": "Krój 6×8 komputerów MSX, z cyrylicą rosyjskiego MSX i literami, których mu brakowało.",
            "cambridge-z88": "Pogrubiony z trzech krojów 6×8 w ROM-ie przenośnego Cambridge Z88, który Z88 ma obok "
                             "cienkiego kroju swojego tekstu. ASCII pochodzi z ROM-u, a reszta jest zrobiona w jego "
                             "proporcjach i grubości.",
            "pico-8": "Font 4×6 konsoli fantasy PICO-8, z cyrylicą narysowaną ręcznie w jego trzech kolumnach i "
                      "kapitalikami zamiast małych liter.",
            "tic-80": "Font 6×8 komputera fantasy TIC-80, który miał tylko ASCII, z rozszerzoną łaciną i cyrylicą.",
        },
        "screen": {
            "zx-spectrum": "ZX Spectrum, 256×192: 32 kolumny",
            "zx-spectrum-6x8": "ZX Spectrum, 256×192: 42 kolumny po 6 pikseli",
            "msx": "MSX, SCREEN 0: 40 kolumn",
            "cambridge-z88": "Ekran LCD Cambridge Z88: 8 jego wierszy na całą szerokość strony",
            "pico-8": "PICO-8, 128×128: 32 kolumny",
            "tic-80": "TIC-80, 240×136: 40 kolumn",
        },
        "names": {
            "Russian": "Rosyjski", "Ukrainian": "Ukraiński", "Belarusian": "Białoruski", "Bulgarian": "Bułgarski",
            "Serbian Cyrillic": "Serbski (cyrylica)", "Macedonian": "Macedoński", "Kazakh": "Kazachski",
            "Tatar": "Tatarski", "Uzbek": "Uzbecki", "Polish": "Polski",
            "Serbian, Croatian, Bosnian and Slovene": "Serbski, chorwacki, bośniacki i słoweński",
            "Turkish": "Turecki", "German": "Niemiecki", "French": "Francuski", "Spanish": "Hiszpański",
            "Portuguese": "Portugalski", "Swedish, Danish and Norwegian": "Szwedzki, duński i norweski",
            "English": "Angielski",
        },
    },
    "de": {
        "name": "Deutsch",
        "locale": "de_DE",
        "title": "Polyglot 8-bit: Schriften von ZX Spectrum, MSX, Z88, PICO-8 und TIC-80 mit Umlauten und Kyrillisch",
        "description": "Freie Pixelschriften von ZX Spectrum, MSX, Cambridge Z88, PICO-8 und TIC-80 mit Umlauten, ß, "
                       "erweitertem Latein und Kyrillisch: Deutsch, Russisch, Ukrainisch, Polnisch, Türkisch und "
                       "mehr. PNG-Tafeln, WOFF2, TTF, BDF und rohe 8×8-Bitmaps in CP1252, ISO 8859-1, CP437 und "
                       "weiteren Codepages.",
        "og_title": "Polyglot 8-bit: klassische 8-Bit-Schriften mit Umlauten und Kyrillisch",
        "og_description": "Schriften von ZX Spectrum, MSX, Cambridge Z88, PICO-8 und TIC-80, die viele Sprachen "
                          "sprechen. PNG, WOFF2, TTF, BDF und rohe 8×8-Bitmaps.",
        "ld_description": "Pixelschriften von ZX Spectrum, MSX, Cambridge Z88, PICO-8 und TIC-80 mit Umlauten, "
                          "erweitertem Latein und Kyrillisch, als PNG-Tafeln, WOFF2, TTF, BDF und rohe 8×8-Bitmaps.",
        "keywords": "ZX Spectrum Schrift, ZX Spectrum Font mit Umlauten, deutscher Zeichensatz, MSX Font, PICO-8 Font, TIC-80 Font, "
                    "Cambridge Z88 Font, Pixelschrift, Pixelfont, Bitmap-Font, 8x8 Font, CP1252, ISO 8859-1, CP437",
        "page_languages": "Diese Seite in einer anderen Sprache",
        "tagline": "Klassische 8-Bit-Schriften, die viele Sprachen sprechen",
        "history": "Die Schriften von ZX Spectrum, MSX und Cambridge Z88 hatten ASCII, ein paar Blockgrafiken und "
                   "sonst fast nichts. Umlaute und ß schrieb man deshalb als ae, oe, ue und ss, oder sie nahmen, "
                   "wie im deutschen 7-Bit-Zeichensatz nach DIN 66003, den Platz der eckigen und geschweiften "
                   "Klammern ein. Wer mehr wollte, zeichnete sich seinen Zeichensatz selbst.",
        "lead": "Hier ist ein Satz von Pixelschriften mit <strong>Umlauten, erweitertem Latein und "
                "Kyrillisch</strong>, gezeichnet im Stil der jeweiligen Schrift: {count} Zeichen für Deutsch, "
                "Russisch, Ukrainisch, Belarussisch, Kasachisch, Tatarisch, Usbekisch, Polnisch, Türkisch, Serbisch "
                "und westeuropäische Sprachen. Frei nutzbar, als PNG-Tafeln, Webfonts, TrueType, BDF und rohe "
                "Bitmaps.",
        "source": "Quelltext auf GitHub",
        "download": "Alles herunterladen (ZIP)",
        "fonts": "Schriften",
        "languages": "Sprachen",
        "formats": "Formate",
        "language": "Sprache",
        "size": "Größe",
        "intro": "Jede Schrift steht auf dem Bildschirm ihrer Maschine. Wähle oben eine Sprache oder klicke auf "
                 "einen Bildschirm und tippe deinen eigenen Text.",
        "languages_note": "Jede Schrift hat dieselben {count} Zeichen, also decken alle dieselben Sprachen ab. Auch "
                          "die Buchstaben für Kirgisisch, Mongolisch, Italienisch, Niederländisch, Finnisch, "
                          "Estnisch, Albanisch und Katalanisch sind dabei.",
        "not_covered": "Nicht abgedeckt: Tschechisch, Slowakisch, Ungarisch, Rumänisch, Isländisch, die baltischen "
                       "Sprachen, Griechisch und das französische œ. Die ganze Zeichentabelle steht im "
                       "<a href=\"{repo}#the-sheets\">README</a>.",
        "png": "Die Tafel, in der jede Schrift gezeichnet ist und aus der sie gebaut wird: Pixel für Pixel, 16 "
               "Zeichen pro Reihe, Zellen 8 Pixel hoch. Bearbeite sie in jedem Pixeleditor oder zerschneide sie für "
               "den Sprite-Font eines Spiels.",
        "woff2": "Webfonts. Setze sie in einem Vielfachen von 8 px, damit die Pixel quadratisch bleiben.",
        "ttf": "TrueType mit quadratischen Umrissen, für Programme, Editoren und Spiel-Engines.",
        "bdf": "Das offene Format für Bitmap-Schriften, für X11, Display-Bibliotheken für eingebettete Systeme und "
               "Werkzeuge für Bitmap-Schriften.",
        "raw_name": "BIN und C",
        "raw": "Rohe Bitmaps für Retro- und Embedded-Code: 8 Bytes pro Zeichen, ein Byte pro Zeile von oben, das "
               "höchste Bit links. Jeder aufrechte Schnitt liegt in der Reihenfolge der Tafel vor und mit 256 "
               "Zeichen in jeder dieser Codepages: {codepages}. Die ersten 768 Bytes einer <code>.sheet.bin</code> "
               "der ZX-Spectrum-Schrift sind ein Spectrum-Zeichensatz, fertig für <code>CHARS</code>. "
               "<a href=\"{repo}/blob/main/COVERAGE.md\">Was jeder Codepage fehlt</a>.",
        "italics": "Die Kursiven der ZX-Spectrum-Schriften gibt es nur als WOFF2, TTF und BDF. Eine Kursive ist der "
                   "aufrechte Schnitt mit den oberen vier Zeilen einen Pixel nach rechts, deshalb hat sie keine "
                   "PNG-Tafel und keine BIN- oder C-Dateien: Sie lässt sich aus dem aufrechten Schnitt machen.",
        "license": "Lizenz",
        "license_note": "Jede Schrift behält die Lizenz der Schrift, die sie erweitert, und ihre neuen Zeichen haben "
                        "dieselbe: Die Schriften von ZX Spectrum, MSX und Cambridge Z88 stehen unter "
                        "GPL-3.0-or-later, die von PICO-8 unter CC0-1.0 und die von TIC-80 unter MIT. Der "
                        "Lizenztext liegt im Ordner jeder Schrift. Das Build-Skript steht unter MIT.",
        "footer": "Polyglot 8-bit von <a href=\"https://pixelmatter.org/\">Pixel Matter</a>.",
        "heading": "{family}: Schrift mit Umlauten, erweitertem Latein und Kyrillisch",
        "bold": "Fett",
        "italic": "Kursiv",
        "reset": "Text zurücksetzen",
        "type": "Klicke auf den Bildschirm, um deinen eigenen Text zu tippen.",
        "cell": "Zelle {width}×8",
        "face": "1 Schnitt",
        "faces": "{number} Schnitte",
        "sheet": "Schrift {family} {style}: PNG-Tafel mit den Zeichen für erweitertes Latein und Kyrillisch",
        "styles": {"Regular": "Normal", "Bold": "Fett", "Italic": "Kursiv", "Bold Italic": "Fett kursiv"},
        "about": {
            "zx-spectrum": "Die ROM-Schrift des Sinclair ZX Spectrum, 8×8. Kyrillisch und das Latein mit Akzenten "
                           "sind von Hand gezeichnet, der fette Schnitt in einer eigenen Tafel.",
            "zx-spectrum-6x8": "Die Schrift des Spectrum, von Hand in eine Zelle von 6×8 umgezeichnet: 42 Spalten "
                               "auf seinem Bildschirm statt 32.",
            "msx": "Die 6×8-Schrift der MSX-Computer, mit dem Kyrillisch des russischen MSX und den Buchstaben, die "
                   "ihm fehlten.",
            "cambridge-z88": "Die fette der drei 6×8-Schriften im ROM des tragbaren Cambridge Z88, die er neben der "
                             "dünnen seines Textes hat. Ihr ASCII stammt aus dem ROM, der Rest ist in ihren Höhen "
                             "und ihrer Stärke gemacht.",
            "pico-8": "Die 4×6-Schrift der Fantasy-Konsole PICO-8, mit von Hand in ihre drei Spalten gezeichnetem "
                      "Kyrillisch und Kapitälchen als Kleinbuchstaben.",
            "tic-80": "Die 6×8-Schrift des Fantasy-Computers TIC-80, die nur ASCII hatte, mit erweitertem Latein und "
                      "Kyrillisch.",
        },
        "screen": {
            "zx-spectrum": "ZX Spectrum, 256×192: 32 Spalten",
            "zx-spectrum-6x8": "ZX Spectrum, 256×192: 42 Spalten zu 6 Pixeln",
            "msx": "MSX, SCREEN 0: 40 Spalten",
            "cambridge-z88": "LCD des Cambridge Z88: 8 seiner Zeilen, so breit wie die Seite",
            "pico-8": "PICO-8, 128×128: 32 Spalten",
            "tic-80": "TIC-80, 240×136: 40 Spalten",
        },
        "names": {
            "Russian": "Russisch", "Ukrainian": "Ukrainisch", "Belarusian": "Belarussisch", "Bulgarian": "Bulgarisch",
            "Serbian Cyrillic": "Serbisch (kyrillisch)", "Macedonian": "Mazedonisch", "Kazakh": "Kasachisch",
            "Tatar": "Tatarisch", "Uzbek": "Usbekisch", "Polish": "Polnisch",
            "Serbian, Croatian, Bosnian and Slovene": "Serbisch, Kroatisch, Bosnisch und Slowenisch",
            "Turkish": "Türkisch", "German": "Deutsch", "French": "Französisch", "Spanish": "Spanisch",
            "Portuguese": "Portugiesisch", "Swedish, Danish and Norwegian": "Schwedisch, Dänisch und Norwegisch",
            "English": "Englisch",
        },
    },
}
