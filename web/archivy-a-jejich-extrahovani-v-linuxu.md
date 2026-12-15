---
layout: post
lang: cs
title: "Jak rozbalit tar.gz, zip, rar a 7z v Linuxu"
description: "Jak v Linuxu rozbalit a vytvořit archivy tar.gz, tar.xz, zip, rar a 7z z příkazové řádky. Příkazy tar, unzip, unrar a 7z s příklady."
category: Linux
published: true
redirect_from: /web/Archivy_a_jejich_extrahování_v_Linuxu/
---

Přehled příkazů, kterými v Linuxu rozbalíte nejběžnější archivy. Instalační příkazy platí pro Debian, Ubuntu a odvozené distribuce.

<div class="table-container" markdown="1">

| Archiv | Rozbalení | Výpis obsahu |
|---|---|---|
| .tar.gz, .tgz | `tar xf archiv.tar.gz` | `tar tf archiv.tar.gz` |
| .tar.bz2, .tbz2 | `tar xf archiv.tar.bz2` | `tar tf archiv.tar.bz2` |
| .tar.xz | `tar xf archiv.tar.xz` | `tar tf archiv.tar.xz` |
| .tar.zst | `tar xf archiv.tar.zst` | `tar tf archiv.tar.zst` |
| .zip | `unzip archiv.zip` | `unzip -l archiv.zip` |
| .rar | `unrar x archiv.rar` | `unrar l archiv.rar` |
| .7z | `7z x archiv.7z` | `7z l archiv.7z` |

</div>

## Rozbalení tar.gz, tar.bz2, tar.xz a tar.zst

Tar slouží ke sloučení více souborů do jednoho, o samotnou kompresi se stará další program: gzip, bzip2, xz nebo zstd. Proto mají tyto archivy dvojitou příponu. Současný tar pozná typ komprese sám, stačí tedy vždy stejný příkaz:

```bash
tar xf archiv.tar.gz
```

Chcete-li vidět seznam rozbalovaných souborů, použijte `tar xvf`. Do jiné (existující) složky archiv rozbalíte pomocí volby `-C`:

```bash
tar xf archiv.tar.gz -C /cesta/ke/slozce
```

Samostatný soubor s příponou .gz, který není archivem tar, rozbalíte příkazem `gunzip soubor.gz`. Původní soubor se přitom odstraní, zachováte jej volbou `-k`.

## Rozbalení zip

```bash
sudo apt install unzip
unzip archiv.zip
```

Do jiné složky rozbalíte archiv pomocí volby `-d`:

```bash
unzip archiv.zip -d slozka
```

### Rozbitá čeština v názvech souborů

U archivů vytvořených ve starších Windows se mohou názvy s diakritikou zobrazit špatně. V Debianu a Ubuntu pomůže zadat původní kódování:

```bash
unzip -O CP852 archiv.zip
```

## Rozbalení rar

Formát RAR je proprietární, a proto v Debianu najdete balíček `unrar` v sekci non-free (v Ubuntu multiverse), kterou je třeba mít v nastavení repozitářů povolenou. Poté stačí

```bash
sudo apt install unrar
unrar x archiv.rar
```

Volba `x` zachová strukturu složek. Použijete-li místo ní `e`, všechny soubory se rozbalí do jedné složky. Je-li archiv chráněn heslem, program se na ně zeptá.

Svobodnou alternativou je program `unar`, který je k dispozici v hlavním repozitáři a umí i řadu dalších formátů:

```bash
sudo apt install unar
unar archiv.rar
```

## Rozbalení 7z

V současném Debianu a Ubuntu se balíček jmenuje `7zip`, dříve to byl dnes již nevyvíjený `p7zip`:

```bash
sudo apt install 7zip
7z x archiv.7z
```

Stejně jako u programu unrar platí, že `x` zachová složky a `e` rozbalí vše na jedno místo. Příkaz `7z` zvládne i archivy zip, tar a další.

## Vytvoření archivu

```bash
tar czf archiv.tar.gz slozka/
tar cJf archiv.tar.xz slozka/
zip -r archiv.zip slozka/
7z a archiv.7z slozka/
```

Pro výměnu souborů s uživateli Windows je nejvhodnější zip. Pro zálohy v Linuxu použijte raději tar, protože zachová přístupová práva. Formáty xz a 7z mívají lepší kompresi než gzip, ale jsou pomalejší.

Archiv 7z s heslem, včetně zašifrovaných názvů souborů, vytvoříte takto (na heslo se program zeptá):

```bash
7z a -p -mhe=on archiv.7z slozka/
```

<center><b><a href="../">Přehled technických článků</a></b></center>
