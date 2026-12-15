---
layout: post
lang: cs
title: Jak na instalaci Windows 7 do VirtualBoxu
description: "Jak nainstalovat Windows 7 do VirtualBoxu: řešení chybějícího ovladače CD/DVD, Guest Additions, sdílené složky a chyba VT-x is disabled in the BIOS."
category: Linux
published: true
redirect_from: /web/VirtualBox_a_Windows_7/
---

Tento článek se zabývá instalací Windows 7 ve VirtualBoxu na hostitelském počítači s Debianem.

**Upozornění:** Podpora Windows 7 skončila 14. ledna 2020 a systém nedostává bezpečnostní aktualizace. Virtuální počítač má smysl například pro starý program, který jinde nefunguje. Pokud to jde, odpojte jej od internetu a nepoužívejte jej k bankovnictví ani k práci s citlivými daty.

## Instalace VirtualBoxu

Postup je stejný jako pro jakýkoliv jiný virtuální počítač a najdete jej v článku [VirtualBox v Debianu](/web/virtualbox-a-debian-64bit-na-laptopu-lenovo-t520/).

## Vytvoření nového virtuálního počítače

V úvodní obrazovce VirtualBoxu klikněte na "Nový" ("New"), čímž spustíte průvodce. Vyberte jméno počítače, obraz ISO s Windows 7 a typ operačního systému, který musí odpovídat 32bitové, nebo 64bitové verzi. Určete, kolik operační paměti a místa na disku chcete vyhradit, počítač spusťte a pokračujte v instalaci.

## Chybějící ovladače k CD/DVD mechanice

Při instalaci na vás může vyskočit následující hláška:

```
A required CD/DVD drive device driver is missing. If you have a driver floppy disk, CD, DVD, or USB flash drive, please insert it now.
Note: If the Windows installation media is in the CD/DVD drive, you can safely remove it for this step.
```

Ukončete instalaci, virtuální počítač vypněte a zkuste postupně:

1. **Ověřte obraz ISO.** Častou příčinou je poškozený nebo neúplně stažený soubor.
2. **Zkontrolujte řadič.** V "Nastavení" ("Settings") -> "Úložiště" ("Storage") by měla být mechanika připojena k řadiči SATA (AHCI) nebo IDE. Zkuste ten druhý, než máte nyní.
3. **Instalujete-li z fyzického disku** v mechanice hostitelského počítače, zaškrtněte u mechaniky "Přímý přístup" ("Passthrough").

## Guest Additions a sdílené složky

Pro přenos souborů mezi hostitelským a virtuálním počítačem slouží sdílené složky. Nejprve je třeba doinstalovat "Přídavky pro hosta" ("Guest Additions"):

1. Ve spuštěném virtuálním počítači klikněte v nabídce VirtualBoxu na "Zařízení" ("Devices") -> "Vložit obraz CD disku s přídavky pro hosta" ("Insert Guest Additions CD image").
2. Ve Windows otevřete "Počítač" ("Computer"), v něm připojenou mechaniku a spusťte "VBoxWindowsAdditions".
3. Projděte průvodce instalací ("Next" -> "Next" -> "Install" -> "Finish") a počítač restartujte.

Nejnovější verze přídavků už nemusí s Windows 7 fungovat bez potíží.

Poté nastavte sdílenou složku:

1. V nabídce "Zařízení" ("Devices") -> "Sdílené složky" ("Shared Folders") otevřete nastavení a tlačítkem plus přidejte složku z hostitelského počítače.
2. Zaškrtnete-li automatické připojení ("Auto-mount"), složka se ve Windows zobrazí jako síťový disk.
3. Jinak ji najdete ve správci souborů v části "Síť" ("Network") pod názvem "VBOXSVR".

## Chyba VT-x is disabled in the BIOS

Při spuštění virtuálního počítače na vás může vyskočit hláška:

```
Nepodařilo se otevřít sezení k virtuálnímu počítači Windows 7
VT-X is disabled in the BIOS. (VERR_VMX_MSR_VMXON_DISABLED)
```

Znamená to, že v BIOSu není povolena hardwarová virtualizace, kterou současný VirtualBox vyžaduje. Počítač restartujte, při startu zmáčkněte klávesu pro vstup do BIOSu (často F1, F2 nebo Delete) a položku povolte.

U starších laptopů Lenovo ThinkPad stiskněte modré tlačítko "ThinkVantage", zvolte "F1 to enter the BIOS Setup Utility" -> "Config" -> "CPU", najeďte na položku "Intel (R) Virtualization Technology", stiskněte Enter a vyberte "Enabled". Změny uložte klávesou F10 a počítač poté **úplně vypněte**. Pouhý restart k projevení změny nemusí stačit.

<center><b><a href="../">Přehled technických článků</a></b></center>
