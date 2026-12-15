---
layout: post
lang: cs
title: "Směrodatná odchylka v Excelu a LibreOffice: vzorec, výpočet a graf"
description: "Jak vypočítat směrodatnou odchylku v Excelu (SMODCH.VÝBĚR.S, SMODCH.P) i LibreOffice (STDEV.S, STDEV.P), kdy použít výběrovou a jak ji vložit do grafu."
category: Linux
published: true
redirect_from:
- Směrodatná_odchylka_v_Open⁄LibreOffice
- /web/Směrodatná_odchylka_v_LibreOffice/
---

Směrodatnou odchylku spočítáte v tabulkovém procesoru jedinou funkcí. Pro data, která jsou jen vzorkem z většího celku (nejčastější případ), použijte:

* **Excel (česky):** `=SMODCH.VÝBĚR.S(A2:A9)`
* **LibreOffice Calc:** `=STDEV.S(A2:A9)`

Níže najdete vysvětlení, kdy použít jinou variantu, vzorec, příklad výpočtu a postup, jak směrodatnou odchylku vložit do grafu.

## Co je směrodatná odchylka

Směrodatná odchylka říká, jak moc se hodnoty v souboru typicky liší od průměru. Je-li malá, hodnoty leží blízko průměru, je-li velká, jsou rozptýlené. Uvádí se ve stejných jednotkách jako původní data, takže se dobře čte: průměrná výška 175 cm se směrodatnou odchylkou 7 cm znamená, že se lidé ve skupině od průměru běžně liší o několik centimetrů.

## Výběrová a populační směrodatná odchylka: vzorec

Existují dvě varianty, které se liší pouze jmenovatelem:

* **Populační** (σ): σ = √( Σ(x − průměr)² / n ). Použijte ji, máte-li data o všech členech skupiny, která vás zajímá, například známky všech žáků jedné třídy.
* **Výběrová** (s): s = √( Σ(x − průměr)² / (n − 1) ). Použijte ji, jsou-li data jen vzorkem, ze kterého usuzujete na větší celek, například opakovaná měření nebo dotazník mezi stovkou zákazníků.

Výběrová odchylka vychází vždy o něco větší. U velkých souborů je rozdíl zanedbatelný, u několika málo hodnot je naopak výrazný.

## Příklad výpočtu krok za krokem

Mějme osm hodnot: 2, 4, 4, 4, 5, 5, 7, 9.

1. Průměr je 40 / 8 = 5.
2. Odchylky od průměru jsou −3, −1, −1, −1, 0, 0, 2, 4.
3. Jejich druhé mocniny jsou 9, 1, 1, 1, 0, 0, 4, 16, dohromady 32.
4. Populační směrodatná odchylka: √(32 / 8) = **2**.
5. Výběrová směrodatná odchylka: √(32 / 7) ≈ **2,138**.

Zadáte-li tyto hodnoty do buněk A2 až A9, musí vám funkce níže vrátit stejné výsledky.

## Výpočet směrodatné odchylky v Excelu a LibreOffice Calc

<div class="table-container" markdown="1">

| Co počítám | Excel (česky) | Excel (anglicky) a LibreOffice Calc |
|---|---|---|
| Výběrová směrodatná odchylka | `SMODCH.VÝBĚR.S` | `STDEV.S` |
| Populační směrodatná odchylka | `SMODCH.P` | `STDEV.P` |
| Výběrový rozptyl | `VAR.S` | `VAR.S` |
| Populační rozptyl | `VAR.P` | `VAR.P` |

</div>

LibreOffice používá anglické názvy funkcí i v českém prostředí.

**Pozor na starší názvy v českém Excelu.** Funkce `SMODCH` počítá *populační* odchylku (odpovídá anglické `STDEVP`), zatímco výběrovou počítá `SMODCH.VÝBĚR` (anglicky `STDEV`). Snadno tak spočítáte něco jiného, než jste chtěli. Novější názvy s příponami `.S` a `.P` jsou jednoznačnější.

## Rozptyl a směrodatná odchylka

Rozptyl je druhá mocnina směrodatné odchylky, a naopak směrodatná odchylka je odmocnina z rozptylu. V příkladu výše je populační rozptyl 4 a odchylka √4 = 2. Protože rozptyl vychází v jednotkách na druhou (například cm²), k popisu dat se většinou hodí spíše směrodatná odchylka.

## Směrodatná odchylka v grafu: LibreOffice Calc

Nejprve si vytvořte graf: vyberte oblast dat a klikněte na "Vložit" ("Insert") -> "Graf" ("Chart"). Stejnou ikonu najdete i v nástrojové liště a data můžete vybrat i později.

Na hotový graf dvakrát klikněte, čímž se přepnete do režimu úprav. Poté v hlavním menu zvolte "Vložit" ("Insert") -> "Chybové úsečky Y" ("Y Error Bars"). V části "Chybová kategorie" ("Error Category") máte na výběr:

* **"Konstantní hodnota"** ("Constant Value"): všechny body dostanou stejně velkou úsečku, kterou sami zadáte.
* **"Procentuálně"** ("Percentage"): velikost úsečky je zadané procento z hodnoty bodu.
* **Funkce**: program velikost úsečky sám *spočítá* z hodnot datové řady. Vybrat lze "Standardní chyba" ("Standard Error"), "Směrodatná odchylka" ("Standard Deviation"), "Rozptyl" ("Variance") nebo "Hranice chyby" ("Error Margin"). Výsledek je jeden pro celou řadu.
* **"Oblast buněk"** ("Cell Range"): velikost úseček se načte z buněk. Tuto volbu použijte, máte-li pro každý bod vlastní, již spočítanou směrodatnou odchylku.

Zaškrtnutím "Stejná hodnota pro obě" ("Same value for both") použijete stejnou hodnotu pro kladnou i zápornou část úsečky. V části "Ukazatel chyby" ("Error Indicator") zvolíte, zda se má vykreslit kladná, záporná, nebo obě části.

### Více sloupců s vlastní odchylkou

Máte-li v grafu více datových řad a každá má vlastní směrodatné odchylky, přiřaďte je postupně:

1. Dvojklikem na graf se přepněte do režimu úprav.
2. Klikněte pravým tlačítkem myši na sloupec první řady a vyberte "Vložit chybové úsečky Y" ("Insert Y Error Bars").
3. Zvolte "Oblast buněk" a vyberte buňky se směrodatnými odchylkami této řady.
4. Potvrďte tlačítkem "OK" a postup zopakujte u dalších řad.

Máte-li řad hodně a data jsou uspořádaná stejně, nemusíte oblast pokaždé vybírat myší. Stačí zkopírovat její adresu a změnit písmeno sloupce, například `$List1.$C$2:$C$4` na `$List1.$E$2:$E$4`.

## Směrodatná odchylka v grafu: Excel

Klikněte na graf a na kartě "Návrh grafu" zvolte "Přidat prvek grafu" -> "Chybové úsečky".

Volba "Směrodatná odchylka" v této nabídce spočítá **jednu** odchylku z celé datové řady. Máte-li v grafu průměry a chcete u každého z nich zobrazit jeho vlastní odchylku, zvolte místo ní další možnosti chybových úseček, vyberte vlastní hodnotu a jako kladnou i zápornou chybu zadejte oblast buněk se spočítanými odchylkami.

## Časté otázky

**Kterou variantu použít, když si nejsem jistý?** Ve většině případů výběrovou (`.S`), protože obvykle pracujete se vzorkem, nikoliv s úplnými daty.

**Proč mi funkce vrací chybu #DIV/0!?** Výběrová odchylka potřebuje alespoň dvě čísla. Zkontrolujte, zda nejsou hodnoty uložené jako text.

**Může být směrodatná odchylka záporná?** Ne. Nulová je v případě, že jsou všechny hodnoty stejné.

<center><b><a href="../">Přehled technických článků</a></b></center>
