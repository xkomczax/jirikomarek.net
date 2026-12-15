---
layout: post
lang: cs
title: "Editace ID3 tagů MP3 v Linuxu: alternativy k Mp3tag"
description: "Jak v Linuxu upravit ID3 tagy u MP3 i tagy souborů FLAC a OGG. Programy Kid3, Picard, puddletag, EasyTAG, Ex Falso a eyeD3 jako alternativa k Mp3tag."
category: Linux
published: true
redirect_from: /web/Editace_ID3_tagů_u_MP3_v_Linuxu/
---

Máte-li v počítači sbírku hudby, nejspíše oceníte, když přehrávač dokáže zobrazit alespoň interpreta a název skladby. Problém nastává, pokud tato informace chybí nebo je uvedena špatně. Mnoho přehrávačů umí základní údaje upravit, u stovek skladeb je to ale utrpení. Specializované programy toho zvládnou mnohem více.

Pro úplnost: ID3 tagy používá formát MP3. FLAC a OGG ukládají stejné informace jako takzvané Vorbis comments a soubory M4A mají opět vlastní způsob. Programy níže ale tyto rozdíly řeší za vás.

## Alternativy k Mp3tag pro Linux

Oblíbený Mp3tag existuje pro Windows a macOS, v Linuxu jej lze spustit pouze přes Wine. Nativních alternativ je ale dost:

<div class="table-container" markdown="1">

| Program | Ovládání | Hodí se pro |
|---|---|---|
| puddletag | grafické | přechod z Mp3tag, tabulkové zobrazení |
| Kid3 | grafické i příkazová řádka | univerzální použití, mnoho formátů |
| MusicBrainz Picard | grafické | automatické doplnění podle databáze |
| EasyTAG | grafické | jednoduché úpravy a přejmenování |
| Ex Falso | grafické | úpravy mnoha souborů najednou |
| eyeD3 | příkazová řádka | skripty, pouze MP3 |

</div>

Všechny jsou dostupné v repozitářích Debianu a najdete je i ve většině ostatních distribucí.

## puddletag

[puddletag](https://docs.puddletag.net/) je Mp3tag ze všech programů nejpodobnější. Skladby zobrazuje v tabulce, kde je lze přímo upravovat, podporuje hromadné úpravy a přejmenování souborů podle tagů a naopak.

## Kid3

[Kid3](https://kid3.kde.org/) podporuje kromě MP3 také OGG, FLAC, M4A, WMA a další formáty. Umí převádět mezi verzemi ID3 tagů, pracovat s obaly alb a doplňovat údaje z internetových databází. Součástí projektu je i verze pro příkazovou řádku `kid3-cli`.

## MusicBrainz Picard

[Picard](https://picard.musicbrainz.org/) se hodí v případě, že údaje chybí úplně. Skladbu dokáže rozpoznat podle zvukového otisku a údaje doplní z databáze MusicBrainz. Výsledek si před uložením zkontrolujte, zejména u výběrových alb a méně známých interpretů.

## EasyTAG

EasyTAG je grafický nástroj, který se již příliš nevyvíjí, stále je ale dostupný. Hlavní okno je rozděleno do tří částí: vlevo je stromová adresářová struktura, uprostřed skladby z vybrané složky a vpravo údaje o vybrané skladbě. Dole najdete ještě okénko se záznamem provedených operací. Povedenou drobností je zvýraznění skladeb, které jste změnili a ještě neuložili.

Upravit lze například název, umělce, album, CD, rok, číslo skladby, žánr, komentář, skladatele či autorská práva. Soubory lze podle tagů i přejmenovat a na druhé záložce je možné pracovat s obaly. Nevýhodou je, že méně obvyklé tagy program nezobrazí.

## Ex Falso

Ex Falso je samostatný editor tagů z přehrávače Quod Libet. Na první pohled nabízí méně voleb než EasyTAG, vše je ale uspořádáno přehledně. Vlevo je strom složek a soubory, zbytek plochy zabírají tagy k editaci, a to všechny, které se v souboru nacházejí.

Největší výhodou je práce s více soubory najednou. Z vlastní zkušenosti vím, že ani stovky souborů nejsou na slabém stroji problém. Vlevo označíte soubory, které chcete upravit, a vpravo se zobrazí jejich tagy. Liší-li se hodnoty mezi soubory, program na to upozorní a umožní je sjednotit, což se hodí například pro nastavení stejného názvu alba celé složce.

Na dalších záložkách lze vytvořit tagy podle názvu souboru, přejmenovat soubory podle tagů a automaticky očíslovat skladby.

## eyeD3 pro příkazovou řádku

[eyeD3](https://eyed3.readthedocs.io/) je nástroj napsaný v Pythonu, který pracuje s ID3 tagy souborů MP3. Nainstalujete jej příkazem

```bash
sudo apt install eyed3
```

Zobrazení tagů:

```bash
eyeD3 oblibena-pisnicka.mp3
```

Změna interpreta (hodnotu s mezerou je nutné dát do uvozovek):

```bash
eyeD3 --artist "Karel Gott" oblibena-pisnicka.mp3
```

Nastavení žánru všem souborům MP3 ve složce:

```bash
eyeD3 --genre "Techno" moje-slozka-s-muzikou
```

Změny se zapisují rovnou do souborů, u větších úprav si proto nejdříve udělejte zálohu. Přehled všech voleb zobrazí `eyeD3 --help`.

## Zobrazení všech metadat pomocí ExifTool

ExifTool umí metadata hudebních souborů MP3 pouze číst, nikoliv zapisovat. Chcete-li ale zjistit, co všechno je v souboru uloženo, není nic snazšího než zadat

```bash
exiftool vase-oblibena-pisnicka.mp3
```

V Debianu a Ubuntu se balíček jmenuje `libimage-exiftool-perl`.

<center><b><a href="../">Přehled technických článků</a></b></center>
