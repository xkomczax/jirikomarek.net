---
layout: post
lang: cs
title: "Tipy pro LibreOffice: nezlomitelná mezera, číslování stránek, obsah"
description: "Jak v LibreOffice vložit nezlomitelnou mezeru, číslovat stránky až od určité strany, přidat vlastní nadpis do obsahu, ukotvit řádky v Calcu a další tipy."
category: Linux
published: true
redirect_from:
- /web/Sbírka_tipů_a_triků_pro_Open⁄LibreOffice
- /web/Sbírka_tipů_a_triků_pro_LibreOffice/
---

Krátké návody pro LibreOffice Writer a Calc. Názvy nabídek odpovídají současné české verzi, v závorkách jsou anglické ekvivalenty. V Apache OpenOffice je většina postupů podobná, nabídky se ale mohou jmenovat jinak.

<div class="table-container" markdown="1">

| Zkratka | Co udělá |
|---|---|
| Ctrl+Shift+mezerník | nezlomitelná mezera |
| Ctrl+Shift+- | nezlomitelný spojovník |
| F11 | panel se styly |
| Ctrl+Enter | zalomení stránky |

</div>

## Nezlomitelná mezera v LibreOffice

Nezlomitelnou (nezalomitelnou, pevnou) mezeru vložíte zkratkou **Ctrl+Shift+mezerník**, případně přes "Vložit" ("Insert") -> "Formátovací značka" ("Formatting Mark") -> "Nezlomitelná mezera" ("No-break Space"). Řádek se v jejím místě nezalomí, takže na jeho konci nezůstane osamocená předložka ani číslo oddělené od jednotky.

### Automatické vložení za předložky a spojky

Potřebujete-li nezlomitelné mezery doplnit do celého dokumentu najednou, můžete vyzkoušet rozšíření [Vlnka](https://www.openoffice.cz/file/4_1_1/). Jedná se o starší rozšíření, takže si před jeho použitím dokument zálohujte.

1. Stáhněte si archiv .zip a nerozbalujte jej.
2. V menu zvolte "Nástroje" ("Tools") -> "Rozšíření" ("Extensions") -> "Přidat" ("Add") a vyberte stažený soubor.
3. Restartujte LibreOffice. V hlavním menu přibude položka "Čeština" -> "Vlnka".
4. V zobrazeném okně vyberte, za kterými znaky se mají mezery nahradit, a potvrďte tlačítkem "OK". Po dokončení se zobrazí statistika.

## Nezlomitelný spojovník

Chcete-li, aby se slovo se spojovníkem na konci řádku nezalomilo, vložte místo běžného spojovníku nezlomitelný pomocí **Ctrl+Shift+-**. Zalomení pak proběhne před celým slovem, nebo až za ním.

## Číslování stránek až od určité strany

### Nejjednodušší způsob: titulní stránka

Potřebujete-li pouze vynechat číslo na jedné nebo několika prvních stranách, použijte "Formát" ("Format") -> "Titulní stránka" ("Title Page"). V dialogu nastavíte, kolik titulních stran dokument má a od jakého čísla se má po nich začít číslovat.

### Ruční způsob pomocí stylů stránky

Větší kontrolu máte se dvěma styly stránky:

1. Vložte zápatí přes "Vložit" -> "Záhlaví a zápatí" ("Header and Footer") -> "Zápatí" ("Footer") -> "Výchozí styl stránky" ("Default Page Style"). Do zápatí vložte číslo přes "Vložit" -> "Pole" ("Field") -> "Číslo stránky" ("Page Number").
2. Stiskněte F11, přepněte se na styly stránky, klikněte pravým tlačítkem myši do volného prostoru a vytvořte nový styl, například "Bez čísel". Jako další styl u něj ponechte opět "Bez čísel" a zápatí nezapínejte.
3. Klikněte do textu na první straně a dvojklikem použijte styl "Bez čísel". Číslování zmizí.
4. Klikněte na začátek strany, od které se má číslovat, a zvolte "Vložit" -> "Další zalomení" ("More Breaks") -> "Ruční zalomení" ("Manual Break"). Vyberte "Zalomení stránky", jako styl nastavte "Výchozí styl stránky" a případně zaškrtněte "Změnit číslo stránky", má-li číslování začínat od jedničky.

## Vlastní nadpis v obsahu

Obsah vytvoříte přes "Vložit" -> "Obsah a rejstřík" ("Table of Contents and Index") -> "Obsah, rejstřík nebo seznam použité literatury". Automaticky se v něm objeví odstavce se styly Nadpis 1, Nadpis 2 a tak dále.

Chcete-li do obsahu přidat i odstavce s jiným stylem, například nečíslovaný nadpis:

1. V témže dialogu na kartě "Typ" ("Type") zaškrtněte "Další styly" ("Additional styles") a klikněte na "Přiřadit styly" ("Assign styles").
2. Vyberte styl, který má být v obsahu, a tlačítky dole jej posuňte na požadovanou úroveň. Má-li se styl "Nepodstatný nadpis" zobrazit stejně jako nadpis třetí úrovně, posuňte jej na pozici 3.
3. Potvrďte a dokončete tvorbu obsahu.

Hotový obsah upravíte tak, že na něj kliknete pravým tlačítkem myši a vyberete "Upravit rejstřík" ("Edit Index").

## Kontrola českého pravopisu

Český slovník bývá součástí instalace LibreOffice pro Windows a macOS. V Debianu, Ubuntu a odvozených distribucích jej doinstalujete příkazem

```bash
sudo apt install hunspell-cs libreoffice-l10n-cs
```

Balíček `libreoffice-l10n-cs` přidá i české prostředí programu. Jazyk dokumentu poté nastavíte přes "Nástroje" ("Tools") -> "Jazyk" ("Language") -> "Pro celý text" ("For All Text") -> "čeština". Slovník kontroluje pravopis jednotlivých slov, nikoliv gramatiku, chyby ve shodě nebo čárkách tedy neodhalí.

## Jak ukotvit řádek nebo sloupec v LibreOffice Calc

Nejčastější případ, tedy ukotvení záhlaví tabulky, vyřešíte přes "Zobrazit" ("View") -> "Ukotvit buňky" ("Freeze Cells") -> "Ukotvit první řádek" ("Freeze First Row"), případně "Ukotvit první sloupec" ("Freeze First Column").

Chcete-li ukotvit více řádků a sloupců najednou, klikněte na buňku, která leží hned pod posledním ukotveným řádkem a vpravo od posledního ukotveného sloupce, a zvolte "Zobrazit" -> "Ukotvit řádky a sloupce" ("Freeze Rows and Columns"). Například pro první dva řádky a první sloupec vyberte buňku B3. Opětovným kliknutím na tutéž volbu ukotvení zrušíte.

## Přeškrtnutý text

Označte text, který má být přeškrtnutý, a zvolte "Formát" ("Format") -> "Text" -> "Přeškrtnuté" ("Strikethrough").

## Řazení seznamu podle abecedy

Potřebujete-li ve Writeru seřadit seznam podle abecedy, například seznam literatury, označte jej myší a zvolte "Nástroje" ("Tools") -> "Seřadit" ("Sort"). Pro obyčejné vzestupné řazení podle prvního písmena stačí ponechat výchozí nastavení a kliknout na "OK".

Zkontrolujte ale vybraný jazyk. Je-li nastavena angličtina, program považuje "CH" za dvě samostatná písmena a zařadí je mezi "CG" a "CI", nikoliv mezi "H" a "I".

## Vodorovná čára

Napište na prázdný řádek tři spojovníky (`---`) nebo podtržítka (`___`) a stiskněte Enter. Znaky se automaticky převedou na čáru přes celou šířku textu. Dvojitou čáru vytvoříte stejným způsobem ze tří rovnítek (`===`), další styly čar ze tří hvězdiček, vlnovek nebo znaků #.

Čára je ve skutečnosti ohraničením odstavce, takže ji odstraníte přes "Formát" -> "Odstavec" -> "Ohraničení".

<center><b><a href="../">Přehled technických článků</a></b></center>
