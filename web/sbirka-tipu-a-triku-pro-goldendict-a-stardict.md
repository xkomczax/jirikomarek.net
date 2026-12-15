---
layout: post
lang: cs
title: "GoldenDict-ng: offline česko-anglický slovník zdarma"
description: "Jak nainstalovat slovník GoldenDict-ng na Linux, Windows a macOS, kde stáhnout česko-anglický slovník, jak přidat Wikislovník a zapnout výslovnost."
category: Linux
published: true
redirect_from: /web/Sbírka_tipů_a_triků_pro_GoldenDict_a_StarDict/
---

GoldenDict je svobodný slovníkový program, který po stažení slovníků funguje i bez připojení k internetu. Původní verze se již prakticky nevyvíjí, jejím aktivním pokračovatelem je [GoldenDict-ng](https://github.com/xiaoyifang/goldendict-ng), dostupný zdarma pro Linux, Windows a macOS.

StarDict je samostatný, starší program. Jeho formát slovníků se ale rozšířil natolik, že jej umí číst i GoldenDict, a slovníky označené jako "StarDict" tedy můžete bez obav použít.

## Instalace

* **Debian 13 a novější:** `sudo apt install goldendict-ng`
* **Ostatní linuxové distribuce:** balíček z repozitáře distribuce nebo z Flathubu
* **Windows a macOS:** instalační soubory, na které odkazuje [oficiální návod k instalaci](https://xiaoyifang.github.io/goldendict-ng/install/)

## Kde stáhnout slovníky

* [Michal Čihař na svém webu](https://cihar.com/software/slovnik/) zpřístupnil anglicko-český a česko-anglický slovník a český slovník cizích slov. Projekt už není udržován, slovníky tedy berte jako archivní.
* Slovníky s menším počtem slov, ale pro velké množství jazyků, jsou na adrese [dicts.info](https://www.dicts.info/).
* Wikislovník (Wiktionary) lze připojit přímo v programu, viz níže.

## Jak přidat slovník

1. Stažený slovník rozbalte do složky, například `~/slovniky`. Soubory jednoho slovníku nechte pohromadě.
2. V programu otevřete "Edit" -> "Dictionaries" -> "Sources" -> "Files" a složku přidejte tlačítkem "Add".
3. Zaškrtněte "Recursive", máte-li slovníky v podsložkách, a potvrďte. Program si slovníky zaindexuje.

## Wikislovník a Wikipedie

Ve stejném okně se přepněte na záložku pro Wikipedii (MediaWiki) a přidejte adresu wiki, například `https://cs.wiktionary.org/w` pro český nebo `https://en.wiktionary.org/w` pro anglický Wikislovník. Řádek nezapomeňte aktivovat zaškrtnutím. Tento zdroj na rozdíl od stažených slovníků vyžaduje připojení k internetu.

## Překlad označeného textu

Slovo nemusíte do programu opisovat. GoldenDict umí zobrazit překlad slova označeného v jiném programu ve vyskakovacím okně (scan popup). Ve výchozím nastavení jej vyvoláte dvojitým stiskem Ctrl+C, zkratku lze změnit v nastavení. Ve Waylandu mohou být globální klávesové zkratky omezené.

## Výslovnost (text-to-speech)

GoldenDict-ng umí slova předčítat pomocí hlasů, které máte v systému. Převod textu na řeč přidáte ve stejném okně se zdroji slovníků ("Edit" -> "Dictionaries" -> "Sources") na záložce "Text to Speech".

V Linuxu můžete použít také program eSpeak NG, který funguje offline. Nainstalujte jej příkazem

```bash
sudo apt install espeak-ng
```

Poté na záložce "Programs" přidejte nový řádek, jako "Type" vyberte "Audio" a do pole "Command Line" vložte

```bash
espeak-ng -v en "%GDWORD%"
```

Chcete-li slovíčka předčítat v jiném jazyce, nahraďte `en` jinou zkratkou, například `fr` pro francouzštinu, `de` pro němčinu či `nl` pro nizozemštinu. Nakonec nezapomeňte před uložením změn nový řádek aktivovat zaškrtnutím.

Starší návody (včetně předchozí verze tohoto článku) využívaly neoficiální adresu Překladače Google. Na tu se nelze spolehnout, protože může kdykoliv přestat fungovat.

<center><b><a href="../">Přehled technických článků</a></b></center>
