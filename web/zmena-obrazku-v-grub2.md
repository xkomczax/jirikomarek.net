---
layout: post
lang: cs
title: "Jak změnit pozadí GRUB2: obrázek, barvy, themes a Grub Customizer"
description: "Změna obrázku na pozadí zavaděče GRUB2 přes /etc/default/grub, nastavení barev nabídky, instalace GRUB themes a grafický nástroj Grub Customizer."
category: Linux
published: true
redirect_from: /web/Změna_obrázku_v_GRUB2/
---

Pokud se vám nelíbí monotónní vzhled zavaděče GRUB2, můžete jej změnit a doplnit o líbivý obrázek. Návod je psaný pro Debian a odvozené distribuce (Ubuntu, Linux Mint), odlišnosti jinde jsou uvedeny níže. Pokud váš systém používá jiný zavaděč, například systemd-boot, postup pro vás neplatí.

## Příprava obrázku

GRUB2 umí načíst obrázky ve formátu PNG, JPG a TGA. Ideální je rozlišení odpovídající vašemu monitoru. U PNG použijte běžné 8bitové RGB, nikoliv indexované barvy. Převést obrázek zvládne například GIMP.

Nemáte-li vlastní, nainstalujte si sadu hotových fotografií:

```bash
sudo apt install grub2-splashimages
```

Uloží se do složky `/usr/share/images/grub`. Svůj obrázek zkopírujte do složky `/boot/grub`, kam má zavaděč přístup i v případě, že máte zbytek disku šifrovaný:

```bash
sudo cp nas-obrazek.png /boot/grub/
```

## Nastavení obrázku v /etc/default/grub

Otevřete jako root soubor `/etc/default/grub` a přidejte do něj (nebo upravte) řádek:

```bash
GRUB_BACKGROUND="/boot/grub/nas-obrazek.png"
```

Poté nastavení zavaděče aktualizujte:

```bash
sudo update-grub
```

Po restartu uvidíte výsledek na vlastní oči. Starší návody doporučovaly upravit přímo soubor `/etc/grub.d/05_debian_theme`. To už nedělejte, změny v něm mohou způsobit konflikt při aktualizaci balíčku.

Pokud se vám nabídka při startu vůbec nezobrazí, bude pravděpodobně skrytá. V tom případě nastavte v tomtéž souboru `GRUB_TIMEOUT_STYLE=menu` a `GRUB_TIMEOUT=5`.

## Změna barvy písma

Splývá-li písmo s obrázkem, změňte jeho barvu. Na konec souboru `/etc/grub.d/40_custom` přidejte:

```bash
set menu_color_normal=white/black
set menu_color_highlight=yellow/black
```

a znovu spusťte `sudo update-grub`. První řádek určuje barvu běžných položek, druhý barvu právě vybrané. Před lomítkem je barva písma, za ním barva pozadí. Černá na místě pozadí se při použití obrázku chová jako průhledná.

Pro písmo i pozadí lze použít:

```
black, blue, green, cyan, red, magenta, brown, light-gray
```

Pouze pro písmo navíc:

```
dark-gray, light-blue, light-green, light-cyan, light-red, light-magenta, yellow, white
```

## GRUB themes

Chcete-li změnit celý vzhled nabídky včetně písma a ikon, použijte hotové téma. Najdete je například na webu [gnome-look.org](https://www.gnome-look.org/). Stažené téma rozbalte do `/boot/grub/themes/` a v `/etc/default/grub` nastavte cestu k jeho souboru `theme.txt`:

```bash
GRUB_THEME="/boot/grub/themes/nazev-tematu/theme.txt"
```

Poté opět spusťte `sudo update-grub`. Součástí některých témat je instalační skript. Protože se spouští pod rootem, nejdříve si jej přečtěte.

## Grub Customizer

Kdo nechce upravovat soubory ručně, může použít grafický nástroj Grub Customizer. Umí změnit pozadí, barvy, téma, pořadí položek i dobu čekání:

```bash
sudo apt install grub-customizer
```

Počítejte s tím, že si program upravuje skripty v `/etc/grub.d` po svém. Kombinovat jej s ručními úpravami proto nedoporučuji.

## Ostatní distribuce

Příkaz `update-grub` existuje v Debianu a odvozených distribucích. V Arch Linuxu použijte

```bash
sudo grub-mkconfig -o /boot/grub/grub.cfg
```

a ve Fedoře či openSUSE

```bash
sudo grub2-mkconfig -o /boot/grub2/grub.cfg
```

<center><b><a href="../">Přehled technických článků</a></b></center>
