---
layout: post
lang: cs
title: "Jak v Linuxu rozdělit, spojit, zmenšit a otočit PDF + převod JPG do PDF"
description: "Rozdělit PDF, spojit PDF, zmenšit PDF nebo převést JPG do PDF v Linuxu zdarma a offline. Hotové příkazy qpdf, pdfunite, Ghostscript a img2pdf + PDFsam."
category: Linux
published: true
redirect_from: 
- /web/Manipulace_s_PDF_soubory_v_Linuxu/
- /web/Malé_prográmky_v_Linuxu/
- /web/male-programky-v-linuxu/
---

Potřebujete rozdělit PDF na jednotlivé stránky, spojit několik souborů do jednoho, zmenšit jeho velikost nebo otočit naskenovanou stránku? V Linuxu to zvládnete jedním příkazem, zdarma a bez nahrávání dokumentů na cizí server, což se hodí zejména u smluv, faktur a dalších citlivých souborů.

Všechny nástroje použité v tomto článku nainstalujete v Debianu, Ubuntu a odvozených distribucích příkazem:

```bash
sudo apt install qpdf poppler-utils ghostscript img2pdf mupdf-tools
```

<div class="table-container" markdown="1">

| Co potřebuji | Příkaz |
|---|---|
| Rozdělit PDF na stránky | `qpdf --split-pages vstup.pdf stranka-%d.pdf` |
| Vybrat stránky 3 až 7 | `qpdf vstup.pdf --pages . 3-7 -- vyber.pdf` |
| Spojit PDF | `pdfunite prvni.pdf druhy.pdf vysledek.pdf` |
| Převést JPG do PDF | `img2pdf *.jpg -o vysledek.pdf` |
| Zmenšit PDF | `gs` s volbou `-dPDFSETTINGS=/ebook` ([celý příkaz](#jak-zmenšit-pdf)) |
| Otočit PDF | `qpdf --rotate=+90 vstup.pdf vysledek.pdf` |

</div>

## Jak rozdělit PDF

Rozdělení PDF na jednotlivé stránky provede příkaz:

```bash
qpdf --split-pages vstup.pdf stranka-%d.pdf
```

Vzniknou soubory `stranka-1.pdf`, `stranka-2.pdf` a tak dále. U delších dokumentů se čísla doplní nulami, takže soubory zůstanou správně seřazené. Chcete-li soubor rozdělit po více stránkách, například po pěti, použijte `--split-pages=5`.

Potřebujete-li z PDF vybrat pouze některé stránky, vypište je:

```bash
qpdf vstup.pdf --pages . 1,3-7,10 -- vyber.pdf
```

Tečka zastupuje vstupní soubor. Původní PDF zůstane beze změny.

## Jak spojit PDF soubory

Nejjednodušší je příkaz `pdfunite`. Soubory se spojí v pořadí, v jakém je napíšete, a poslední v řadě je název výsledku:

```bash
pdfunite prvni.pdf druhy.pdf treti.pdf vysledek.pdf
```

Pozor, uvedete-li na posledním místě existující soubor, bude přepsán.

Chcete-li z každého souboru použít jen určité stránky, poslouží opět `qpdf`:

```bash
qpdf --empty --pages prvni.pdf 1-3 druhy.pdf 5 -- vysledek.pdf
```

## Převod JPG do PDF

Na převod obrázků do PDF použijte `img2pdf`. Obrázky vloží do dokumentu beze ztráty kvality a bez zbytečného nárůstu velikosti:

```bash
img2pdf *.jpg -o vysledek.pdf
```

Obrázky se seřadí podle názvu. Vlastní pořadí určíte tím, že je vypíšete:

```bash
img2pdf obrazek-1.jpg obrazek-2.jpg obrazek-3.jpg -o vysledek.pdf
```

Mají-li být stránky ve formátu A4, přidejte `--pagesize A4`.

Alternativou je ImageMagick s příkazem `magick *.jpg vysledek.pdf` (ve starších verzích `convert`). Ten ale obrázky znovu komprimuje a v některých distribucích má z bezpečnostních důvodů zápis do PDF zakázaný. Poznáte to podle chybové hlášky "not allowed by the security policy".

## Jak zmenšit PDF

Je-li soubor příliš velký například na odeslání e-mailem, zmenšete jej pomocí programu Ghostscript:

```bash
gs -sDEVICE=pdfwrite -dPDFSETTINGS=/ebook -dNOPAUSE -dBATCH -dQUIET -sOutputFile=vysledek.pdf vstup.pdf
```

Místo `/ebook` můžete použít jiné nastavení:

<div class="table-container" markdown="1">

| Nastavení | Kvalita a velikost |
|---|---|
| `/screen` | nejnižší kvalita, nejmenší velikost (obrázky zhruba 72 dpi) |
| `/ebook` | střední kvalita, vhodná pro čtení na obrazovce (150 dpi) |
| `/printer` | vysoká kvalita pro tisk (300 dpi) |
| `/prepress` | nejvyšší kvalita pro tiskárny (300 dpi, zachování barev) |

</div>

Nejvíce se zmenší dokumenty s obrázky a skeny. PDF složené převážně z textu se zmenší jen málo, někdy se může dokonce zvětšit. Výsledek si proto před smazáním originálu zkontrolujte.

## Jak otočit PDF

Všechny stránky otočíte o 90° po směru hodinových ručiček takto:

```bash
qpdf --rotate=+90 vstup.pdf vysledek.pdf
```

Pro otočení na druhou stranu použijte `-90`, pro otočení vzhůru nohama `+180`. Chcete-li otočit pouze některé stránky, připište je za dvojtečku:

```bash
qpdf --rotate=+90:2-4 vstup.pdf vysledek.pdf
```

Dříve používané příkazy `pdf90`, `pdf180` a `pdf270` z balíčku pdfjam už v jeho současných verzích nejsou.

## Rozřezání naskenované dvoustrany

Máte-li naskenovanou knihu tak, že je na každé stránce PDF celá dvoustrana, rozřízněte ji svisle na poloviny:

```bash
mutool poster -x 2 sken.pdf rozdeleno.pdf
```

Každá polovina se stane samostatnou stránkou. Příkaz řeže přesně uprostřed, takže funguje nejlépe u rovně naskenovaných dokumentů.

## PDFsam: rozdělení a spojení PDF bez příkazové řádky

Dáváte-li přednost grafickému prostředí, vyzkoušejte [PDFsam Basic](https://pdfsam.org/download-pdfsam-basic/). Je zdarma a umí PDF spojovat, rozdělovat, otáčet i vybírat z něj stránky. Na webu najdete balíček .deb pro Debian a Ubuntu a také archiv pro ostatní distribuce. Verze v repozitářích bývá výrazně starší.

Po spuštění vyberte na úvodní obrazovce požadovanou funkci, například "Merge" pro spojení nebo "Split" pro rozdělení, přetáhněte do okna soubory, nastavte cíl a klikněte na "Run".

<center><b><a href="../">Přehled technických článků</a></b></center>
