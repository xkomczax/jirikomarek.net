---
layout: post
lang: cs
title: "Mapy zdarma do Garminu (OpenStreetMap) a geocaching na Garmin Oregon"
description: "Jak nahrát mapy OpenStreetMap zdarma do GPS navigace Garmin (gmapsupp.img) a jak stáhnout kešky přes GeoGet do Garmin Oregon 650."
category: GPS
published: true
redirect_from: /web/Geocaching_na_GPS_navigaci_Garmin_Oregon_650/
---

Outdoorová GPS navigace Garmin Oregon 650 se už neprodává, stále ale poslouží výborně. Návod ukazuje, jak do ní zdarma nahrát mapy a jak do ní dostat kešky pro geocaching. Postup je podobný i u dalších turistických navigací Garmin s podporou vlastních map.

## Mapy OpenStreetMap zdarma do navigace Garmin

Mapy OpenStreetMap jsou k dispozici zdarma a pod svobodnou licencí. Do navigace je nahrajete takto:

1. Jděte na stránku [garmin3.bbbike.org](https://garmin3.bbbike.org/) a vyberte zemi. Chcete-li jen část území, zaškrtněte "Enable manual tile selection" a vyberte ji ručně.
2. Klikněte na "Download map now!". U vlastního výběru zadejte e-mailovou adresu a počkejte, než vám dojde zpráva, že je mapa vygenerovaná. Může to trvat hodiny, někdy i dny.
3. Z nabízených souborů stáhněte `osm_generic_gmapsupp.zip` a rozbalte jej.
4. Soubor `gmapsupp.img` zkopírujte na SD kartu do složky `Garmin`. Není-li na kartě, vytvořte ji. Mapu nevkládejte přímo do paměti zařízení.
5. Navigaci bezpečně odpojte a zapněte. Mapu případně aktivujte v nastavení map.

Bude-li vám v mapě něco chybět, neváhejte a [data doplňte](https://wiki.openstreetmap.org/wiki/Cs:Pr%C5%AFvodce_za%C4%8D%C3%A1te%C4%8Dn%C3%ADka) ;-)

## Stahování kešek přes GeoGet (Windows)

Budete potřebovat program [GeoGet](https://www.geoget.cz/doku.php), který je z českých luhů a hájů, a plugin [GPX Garmin](https://www.geoget.cz/doku.php/user:skript:gpxgarmin), který generuje soubory pro novější navigace Garmin. Počítejte s tím, že s bezplatným účtem na Geocaching.com je stahování podrobností o keškách omezené, plný přístup má členství Premium.

1. V GeoGetu se přihlaste k účtu Geocaching.com a v hlavním menu zvolte "Databáze" -> "Import" -> "Stáhnout kešky...".
2. Přepněte se na záložku "Středový bod a poloměr" a vložte souřadnice místa, okolo kterého chcete kešky stáhnout. Souřadnice zjistíte v libovolné mapové aplikaci, například na [mapy.com](https://mapy.com/) (dříve mapy.cz).
3. Po vložení souřadnic nezapomeňte kliknout ještě na vedlejší tlačítko "Zapsat"!
4. Níže zadejte, v jak velkém okruhu se mají kešky stahovat, a klikněte na "OK".
5. Po dokončení se objeví okénko s informací, kolik keší program stáhl, kolik nových přidal a kolik aktualizoval. Tlačítkem "Zobrazit" vypíšete jejich seznam.

## Export kešek do Garminu

V hlavním menu klikněte na "Seznam" -> "Export..." a vyberte možnost "GPS - GPX Garmin - pro nové Garmin GPS". Soubor uložte v navigaci do složky `Garmin/GPX`.

**TIP**: Pojmenovávejte soubory .gpx tak, aby bylo zřejmé, k jakému datu a místu se vztahují, například *2015-05-11-prerov-25km.gpx*. Budete-li chtít danou oblast aktualizovat nebo navštívit místo v jejím okolí, hned víte, jak stará jsou data a čeho se týkají.

## Bez GeoGetu: Pocket Queries

Členové Premium si mohou na Geocaching.com připravit takzvané Pocket Queries, tedy výběr kešek ke stažení v jednom souboru. Stažený archiv rozbalte a soubory .gpx zkopírujte do stejné složky `Garmin/GPX`. Tento způsob funguje i v Linuxu a na macOS.

<center><b><a href="../">Přehled technických článků</a></b></center>
