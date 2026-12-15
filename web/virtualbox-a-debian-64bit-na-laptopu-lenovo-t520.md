---
layout: post
lang: cs
title: "VirtualBox v Debianu: instalace, Guest Additions a sdílené složky"
description: "Návod na VirtualBox 7 v Debianu: instalace z repozitáře Oracle, Extension Pack, Guest Additions, sdílené složky a povolení VT-x v BIOSu."
category: Linux
published: true
redirect_from: /web/VirtualBox_a_Debian_64bit_na_laptopu_Lenovo_T520/
---

Tento článek popisuje instalaci VirtualBoxu na počítači s Debianem (hostitel) a spuštění Debianu ve virtuálním počítači (host). Zajímá-li vás instalace Windows 7 do virtuálního počítače, [přejděte na daný článek](/web/virtualbox-a-windows-7/).

## Instalace VirtualBoxu v Debianu

VirtualBox není součástí repozitářů stabilního Debianu. Nainstalujte jej proto z repozitáře společnosti Oracle. Nejdříve přidejte její klíč:

```bash
sudo apt install wget gnupg
wget -O- https://www.virtualbox.org/download/oracle_vbox_2016.asc | sudo gpg --yes --dearmor --output /usr/share/keyrings/oracle-virtualbox-2016.gpg
```

Poté přidejte repozitář. Příklad platí pro Debian 13 (Trixie), u jiné verze změňte její název:

```bash
echo "deb [arch=amd64 signed-by=/usr/share/keyrings/oracle-virtualbox-2016.gpg] https://download.virtualbox.org/virtualbox/debian trixie contrib" | sudo tee /etc/apt/sources.list.d/virtualbox.list
```

A nakonec VirtualBox nainstalujte společně s hlavičkovými soubory jádra, které potřebuje k sestavení svých modulů:

```bash
sudo apt update
sudo apt install linux-headers-amd64 dkms virtualbox-7.2
```

Aktuální verzi a instalační balíčky pro další distribuce najdete na [webu VirtualBoxu](https://www.virtualbox.org/wiki/Linux_Downloads). Máte-li zapnutý Secure Boot, může být nutné moduly jádra podepsat, jinak se nenačtou.

VirtualBox poté spouštějte jako běžný uživatel, nikoliv jako root.

### Extension Pack

Rozšiřující balíček Extension Pack přidává některé funkce navíc, ale má jinou licenci než samotný VirtualBox. Zdarma je pro osobní použití a výuku, ve firmě k němu potřebujete placenou licenci. Pro postup v tomto článku jej nepotřebujete.

## Vytvoření nového virtuálního počítače

V úvodní obrazovce VirtualBoxu klikněte na "Nový" ("New"), čímž spustíte průvodce. Vyberte jméno počítače, instalační obraz ISO, typ operačního systému a určete, kolik operační paměti, procesorů a místa na disku chcete vyhradit. Poté počítač spusťte a pokračujte v běžné instalaci vybraného systému.

## Povolení virtualizace (VT-x, AMD-V) v BIOSu

Současný VirtualBox vyžaduje, aby měl procesor zapnutou hardwarovou virtualizaci. Na novějších počítačích bývá povolena, na starších ji možná budete muset zapnout.

Na laptopu Lenovo T520 zmáčkněte po zapnutí modré tlačítko "ThinkVantage", přejděte do BIOSu a vyberte "Config" -> "CPU" -> "Intel (R) Virtualization Technology" -> "Enabled". Změnu uložte pomocí "Save & Exit". U jiných počítačů hledejte v BIOSu/UEFI položky jako "Intel VT-x", "Virtualization Technology" nebo "SVM Mode" (AMD).

## Instalace Guest Additions

"Přídavky pro hosta" ("Guest Additions") přidají do virtuálního počítače sdílené složky, společnou schránku a přizpůsobení rozlišení. Následující příkazy spouštějte **ve virtuálním počítači**, nikoliv v hostitelském.

Nejprve nainstalujte balíčky potřebné k sestavení modulů:

```bash
sudo apt install build-essential dkms linux-headers-$(uname -r)
```

V nabídce okna s virtuálním počítačem klikněte na "Zařízení" ("Devices") -> "Vložit obraz CD disku s přídavky pro hosta" ("Insert Guest Additions CD image"). Nepřipojí-li se obraz sám, připojte jej a spusťte instalaci:

```bash
sudo mount /dev/cdrom /mnt
sudo sh /mnt/VBoxLinuxAdditions.run
```

Po dokončení virtuální počítač restartujte.

## Sdílené složky

1. V nabídce okna s virtuálním počítačem zvolte "Zařízení" ("Devices") -> "Sdílené složky" ("Shared Folders") a otevřete jejich nastavení.
2. Tlačítkem plus přidejte složku z hostitelského počítače a pojmenujte ji, například "sdilena".
3. Zaškrtněte automatické připojení ("Auto-mount") a trvalé nastavení ("Make Permanent").
4. Ve virtuálním počítači přidejte svého uživatele do skupiny `vboxsf` a počítač restartujte:

```bash
sudo usermod -aG vboxsf $USER
```

Složka se poté objeví jako `/media/sf_sdilena`.

Chcete-li ji připojit jinam, udělejte to ručně. První parametr je jméno zadané ve VirtualBoxu, druhý je složka **ve virtuálním počítači**, která už musí existovat:

```bash
mkdir ~/sdilena
sudo mount -t vboxsf -o uid=$(id -u),gid=$(id -g) sdilena ~/sdilena
```

## Přesunutí minipanelu na horní okraj obrazovky

Používáte-li virtuální počítač v celoobrazovkovém (fullscreen) režimu, možná vám nevyhovuje umístění minipanelu s nabídkou VirtualBoxu, který je ve výchozím nastavení dole. Sám jsem jej při výběru okna jiného programu občas omylem vyvolal. Nahoru jej přesunete v nastavení virtuálního počítače v části "Uživatelské rozhraní" ("User Interface"), kde u volby "Malá nástrojová lišta" ("Mini ToolBar") zaškrtnete zobrazení nahoře na obrazovce ("Show at Top of Screen").

<center><b><a href="../">Přehled technických článků</a></b></center>
