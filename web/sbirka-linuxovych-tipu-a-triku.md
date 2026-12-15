---
layout: post
lang: cs
title: "Linux tipy a triky: užitečné příkazy pro Debian a Ubuntu"
description: "Praktické linuxové příkazy pro Debian a Ubuntu: nefunkční DNS, hledání balíčků, uvolnění místa, hromadné přejmenování, nahrazování textu a mod_rewrite."
category: Linux
published: true
redirect_from:
- /web/OpenNIC_a_jeho_zprovoznění_v_Linuxu
- /web/Pár_tipů_k_používání_programu_JAlbum
- /web/Sbírka_linuxových_tipů_a_triků/
---

Sbírka krátkých linuxových příkazů a řešení problémů, se kterými se můžete setkat v Debianu, Ubuntu a odvozených distribucích.

## Balíčky a systém

### Nefunkční DNS

Pokud vám nefunguje web, vyzkoušejte, zda je dostupná IP adresa a zda funguje i doménové jméno:

```bash
ping -c 4 8.8.8.8
ping -c 4 google.com
```

Funguje-li pouze první příkaz, máte problém s DNS. Soubor `/etc/resolv.conf` dnes obvykle spravuje systém a ruční změny v něm přepíše. Servery DNS proto nastavte v NetworkManageru. Název připojení zjistíte prvním příkazem:

```bash
nmcli connection show
nmcli connection modify "NAZEV" ipv4.dns "1.1.1.1 8.8.8.8" ipv4.ignore-auto-dns yes
nmcli connection up "NAZEV"
```

### Zjištění verze balíčku

```bash
apt policy BALICEK
```

### Vyhledávání balíčků

Balíčky dostupné k instalaci vyhledáte podle názvu a popisu příkazem

```bash
apt search vyraz
```

Seznam nainstalovaných balíčků, případně jen těch, které obsahují část názvu:

```bash
dpkg --list
dpkg --list | grep cast-nazvu-balicku
```

### Uvolnění místa na disku

Stažené instalační balíčky, nepotřebné závislosti a staré systémové záznamy mohou zabírat překvapivě velké množství místa:

```bash
sudo apt clean
sudo apt autoremove
sudo journalctl --vacuum-size=200M
```

Příkaz `apt autoremove` před smazáním vypíše seznam balíčků. Zkontrolujte, zda mezi nimi není něco, co používáte.

### Doplňování názvů balíčků klávesou Tab

```bash
sudo apt install bash-completion
```

Poté otevřete nový terminál. Doplňovat se budou parametry příkazů i názvy balíčků.

### Synchronizace času

```bash
sudo timedatectl set-ntp true
timedatectl status
```

Není-li synchronizace podporována, nainstalujte balíček `systemd-timesyncd`.

### Kontrola disku po restartu

Dříve používaný soubor `/forcefsck` už současné systémy nemusí respektovat. Při startu počítače místo toho v nabídce zavaděče GRUB stiskněte klávesu E, na konec řádku začínajícího slovem `linux` přidejte `fsck.mode=force` a pokračujte pomocí Ctrl+X. Změna platí pouze pro jedno spuštění.

### Změna locales

Zobrazují-li programy hlášky o chybějícím nebo změněném nastavení locales, vygenerujte si potřebný jazyk:

```bash
sudo dpkg-reconfigure locales
```

## Soubory a text

### Hromadné přejmenování souborů

```bash
sudo apt install rename
rename -n 's/puvodni-jmeno/nove-jmeno/' *.jpg
```

Volba `-n` pouze vypíše, co by se stalo. Vypadá-li výsledek správně, spusťte příkaz bez ní. V distribucích mimo rodinu Debianu může mít příkaz `rename` jinou syntaxi.

### Hromadné nahrazování textu ve více souborech

Nahrazení řetězce "xxx" řetězcem "yyy" ve všech souborech .php v aktuální složce a podsložkách:

```bash
find . -name '*.php' -exec sed -i 's/xxx/yyy/g' {} +
```

Příkaz soubory rovnou přepisuje, nejdříve si je tedy zálohujte.

### Převod kódování souboru

```bash
iconv -f WINDOWS-1250 -t UTF-8 puvodni.txt > novy.txt
```

### Hromadné stažení souborů z webové stránky

Potřebujete-li stáhnout všechny soubory určitého typu, na které stránka odkazuje, není třeba klikat na každý zvlášť:

```bash
wget -nd -r -l1 --no-parent -A.mp3 https://www.example.com/music/
```

Program wget nebude vytvářet adresáře (`-nd`), bude stahovat rekurzivně (`-r`) do první úrovně (`-l1`), nepůjde do nadřazeného adresáře (`--no-parent`) a uloží pouze soubory s příponou .mp3 (`-A.mp3`).

## Obrázky

### Otáčení fotek podle EXIF informací

Většina prohlížečů fotky otáčí podle údaje uloženého v hlavičce EXIF. Chcete-li je mít otočené skutečně, spusťte ve složce s fotkami:

```bash
sudo apt install jhead libjpeg-turbo-progs
jhead -autorot *.jpg
```

### Změna velikosti a kvality obrázků

Příkaz `mogrify` z balíčku ImageMagick standardně přepisuje původní soubory. S volbou `-path` uloží výsledek do jiné složky:

```bash
mkdir zmensene
mogrify -path zmensene -resize 50% -quality 85 *.jpg
```

### Převod JPG do PDF

Postup najdete v samostatném článku [Jak v Linuxu rozdělit, spojit, zmenšit a otočit PDF + převod JPG do PDF](/web/manipulace-s-pdf-soubory-v-linuxu/#převod-jpg-do-pdf).

## Desktop

### Nastavení výchozího prohlížeče

```bash
xdg-settings set default-web-browser firefox-esr.desktop
```

Název souboru závisí na prohlížeči a distribuci. Dostupné najdete ve složce `/usr/share/applications`.

### Přepínání české a anglické klávesnice oběma klávesami Shift

Pro prostředí X11, například Openbox:

```bash
setxkbmap -layout 'us,cz' -variant ',qwerty' -option grp:shifts_toggle
```

Ve Waylandu tento příkaz nefunguje, klávesnici tam nastavíte v nastavení svého desktopového prostředí.

### Restart zaseknuté Plasmy (KDE)

Nejde-li rozbalit ovládání hlasitosti nebo se nezobrazují spuštěné programy, restartujte panel a plochu:

```bash
systemctl --user restart plasma-plasmashell
```

Plasma na chvíli zmizí, ale po pár vteřinách se opět objeví. Otevřených programů se to nedotkne.

### Chybějící pluginy GStreameru

Vypíše-li přehrávač hlášku "Your GStreamer installation is missing a plug-in", doinstalujte dodatečné kodeky:

```bash
sudo apt install gstreamer1.0-plugins-bad gstreamer1.0-plugins-ugly gstreamer1.0-libav
```

## Webový server

### Zapnutí mod_rewrite v Apache2

Nefunguje-li přesměrování pomocí souboru `.htaccess`, zjistěte nejprve, zda je modul načten:

```bash
sudo apache2ctl -M | grep rewrite
```

Pokud příkaz nic nevypíše, modul zapněte:

```bash
sudo a2enmod rewrite
sudo systemctl restart apache2
```

Druhou častou příčinou je zakázané použití souborů `.htaccess`. V souboru `/etc/apache2/apache2.conf` najděte sekci `<Directory /var/www/>` a změňte v ní `AllowOverride None` na

```
AllowOverride All
```

Poté Apache znovu restartujte.

### Zobrazení chybových hlášek v PHP

Cestu k používanému konfiguračnímu souboru zjistíte podle nainstalované verze PHP, například `/etc/php/8.4/apache2/php.ini`. V něm nastavte

```
display_errors = On
```

a restartujte Apache. Na veřejně dostupném serveru nechte volbu vypnutou, protože hlášky mohou prozradit citlivé údaje.

<center><b><a href="../">Přehled technických článků</a></b></center>
