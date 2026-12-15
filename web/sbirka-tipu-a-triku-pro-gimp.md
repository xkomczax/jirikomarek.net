---
layout: post
lang: cs
title: "GIMP 3 návod: export do JPG, převod do CMYK, bělení zubů a další tipy"
description: "Jak v editoru GIMP 3 uložit obrázek jako JPG, odstranit pozadí, převést RGB do CMYK pro tisk, vybělit zuby a odstranit fialové okraje."
category: Linux
published: true
redirect_from: /web/Sbírka_tipů_a_triků_pro_GIMP/
---

[GIMP](https://www.gimp.org/) je svobodný grafický program, který je zdarma a legálně dostupný pro Windows, macOS, Linux a další unixové operační systémy. Existuje pro něj obsáhlá dokumentace, tutoriály a samozřejmě i FAQ neboli často kladené otázky. Následující tipy platí pro GIMP 3.

## Jak uložit obrázek v GIMPu jako JPG
Na rozdíl od jiných programů je pro uložení běžného obrázku v GIMPu potřeba použít volbu *Soubor* -> *Exportovat jako...* (*Export As...*). Ta umožňuje uložit obrázek ve formátu JPG, PNG, GIF, ale i WebP, HEIF a v mnoha dalších formátech. Formát se určí podle přípony, kterou napíšete do názvu souboru.

Pokud byste použili pouze funkci *Uložit jako...* (*Save As...*), vaše rozdělané dílo se uloží jako soubor XCF. Ten sice nejde prohlížet téměř v žádném jiném programu, ale výhoda je, že se v něm zachovají vrstvy, masky, cesty a další data. Díky tomu můžete v budoucnu v úpravách pokračovat a teprve hotové dílo exportovat do některého z rozšířených formátů. Historie kroků zpět se ovšem neukládá ani do XCF.

<img src="/img/other/gimp-exportovat-obrazek-jako.webp" alt="Export obrázku v programu GIMP" loading="lazy">

## Jak v GIMPu odstranit pozadí
1. Klikněte pravým tlačítkem na vrstvu a zvolte "Přidat alfa kanál" ("Add Alpha Channel"). Bez něj by se místo průhlednosti objevila barva pozadí.
2. Má-li obrázek jednobarevné pozadí, klikněte na něj nástrojem pro přibližný výběr (kouzelná hůlka, klávesa U). U členitějších motivů použijte nástroj "Výběr popředí" ("Foreground Select") a výběr poté invertujte zkratkou Ctrl+I.
3. Stiskněte klávesu Delete. Vybraná část zprůhlední.
4. Obrázek exportujte do PNG nebo WebP. Formát JPG průhlednost nepodporuje.

## Makra a hromadné úpravy
GIMP neumí nahrávat klasická makra. Plugin GimpScripter, který je částečně nahrazoval, byl určen pro GIMP 2.8 a v současné verzi nefunguje. Často opakované operace si ale můžete zjednodušit jinak:

* Poslední použitý filtr zopakujete klávesovou zkratkou Ctrl+F nebo volbou "Filtry" ("Filters") -> "Zopakovat poslední" ("Repeat Last").
* Nastavení mnoha filtrů si lze přímo v jejich dialogu uložit jako předvolbu.
* Pro složitější postupy je možné napsat skript v jazyce Script-Fu nebo Python.
* Pro hromadné zmenšení nebo převod fotek bývá rychlejší ImageMagick. Pozor, `mogrify` bez volby `-path` přepisuje původní soubory:

```bash
mkdir zmensene
magick mogrify -path zmensene -resize 1600x1600 -quality 85 *.jpg
```

## Jak převést obrázek z RGB do CMYK v GIMPu
Dříve byl k převodu potřeba plugin Separate+, který je určen pro GIMP 2 a již se nevyvíjí. GIMP 3 umí soubory v CMYK exportovat sám. Samotné úpravy stále probíhají v RGB, do CMYK se obrázek převede až při exportu.

1. **Sežeňte si barevný profil (ICC).** Ideálně se zeptejte tiskárny, který požaduje. Pro ofsetový tisk na natíraný papír se v Evropě používá například PSO Coated v3 (FOGRA51), u starších zakázek ISO Coated v2 (FOGRA39). Oba profily nabízí zdarma organizace [ECI](https://www.eci.org/).
2. **Nastavte profil.** Zvolte "Obrázek" ("Image") -> "Správa barev" ("Color Management") -> "Profil náhledu tiskového výstupu" ("Soft-Proofing Profile") a vyberte stažený soubor. Ve stejné nabídce nastavíte také záměr reprodukce a kompenzaci černého bodu.
3. **Zkontrolujte náhled.** Volba "Zobrazení" ("View") -> "Správa barev" -> "Náhled tiskového výstupu" ("Proof Colors") napodobí výsledné barvy na monitoru. Syté odstíny mohou vyblednout, protože CMYK jich obsáhne méně než RGB. Spolehlivý je náhled pouze na zkalibrovaném monitoru.
4. **Exportujte.** Zvolte "Soubor" -> "Exportovat jako...", vyberte formát TIFF, JPG nebo PSD a v dialogu exportu zaškrtněte "Export as CMYK".

Původní verzi v RGB si vždy ponechte uloženou jako XCF, převod do CMYK je ztrátový.

## Bělení zubů a očí v GIMPu

1. Otevřete si fotku usmívajícího se člověka, klikněte pravým tlačítkem v panelu vrstev a zvolte "Nová vrstva" ("New Layer"). V položce "Vyplnit s" ("Fill with") vyberte průhlednost ("Transparency").
2. Nahoře v panelu vrstev změňte "Režim" ("Mode") na sytost v modelu HSV ("HSV Saturation").
3. Vyberte kreslicí nástroj "Štětec" ("Paintbrush") a černou barvou přetřete plochu zubů či očního bělma. Barva se tím odstraní, jas zůstane zachován.
4. Plně odbarvené zuby vypadají nepřirozeně, proto snižte "Krytí" ("Opacity") vrstvy zhruba na 50–80 %.

Podobně lze obarvit rty či zvýraznit barvu očí: použijte jinou barvu a režim vrstvy pro barvu nebo odstín. Budete-li někoho takto "malovat rtěnkou", nezapomeňte rozmazat okraje takovéto "malůvky".

## Odstranění chromatické aberace (fialových okrajů)

Fialové okraje (anglicky purple fringing) se objevují na kontrastních hranách, například u větví proti obloze. Plugin Purple Fringe Fix, který se k jejich odstranění používal, byl určen pro GIMP 2. Dnes máte dvě lepší možnosti:

* **Fotíte-li do RAW,** odstraňte vadu už při vyvolání. Darktable i RawTherapee mají pro chromatickou aberaci vlastní nástroje a zpravidla poskytnou lepší výsledek.
* **Máte-li jen JPG,** duplikujte vrstvu, zvolte "Barvy" ("Colors") -> "Odstín-sytost" ("Hue-Saturation"), vyberte purpurovou (M), případně modrou (B), a snižte její sytost. Poté vrstvě přidejte černou masku a bílým štětcem odkryjte pouze postižené hrany, aby nevybledly ostatní fialové předměty na fotce.

<center><b><a href="../">Přehled technických článků</a></b></center>
