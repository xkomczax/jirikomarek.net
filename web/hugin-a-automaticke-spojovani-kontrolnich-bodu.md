---
layout: post
lang: cs
title: "Hugin: jak spojit fotky do panoramatu zdarma (návod)"
description: "Návod na Hugin, program zdarma pro Windows, macOS i Linux, který automaticky spojí fotky do panoramatu. Focení, zarovnání, ořez i ruční kontrolní body."
category: Linux, Grafika
published: true
redirect_from: /web/Hugin_a_automatické_spojování_kontrolních_bodů
---

[Hugin](https://hugin.sourceforge.io/) je svobodný program, pomocí kterého můžete ze série fotek vytvořit jednu velkou. Společné body na fotkách dnes hledá automaticky, takže jednoduché panorama zvládnete na pár kliknutí. Na ukázky panoramat se můžete podívat v mé [fotogalerii](/).

## Kde Hugin stáhnout

Verze pro Windows a macOS najdete na [oficiálním webu](https://hugin.sourceforge.io/download/). V Debianu, Ubuntu a odvozených distribucích jej nainstalujete příkazem

```bash
sudo apt install hugin
```

## Jak fotit panorama

* Sousední fotky by se měly překrývat zhruba o třetinu.
* Nastavte manuální expozici a pevné vyvážení bílé, ať na sebe snímky navazují i barevně.
* Během focení neměňte ohniskovou vzdálenost ani zaostření.
* Pozor na pohybující se předměty (lidé, vozidla), které jsou na každé fotce jinde.

## Spojení fotek ve třech krocích

Po spuštění se zobrazí jednoduché rozhraní s průvodcem ("Assistant"):

1. **"Load images..."**: vyberte fotky, které se mají spojit. Více fotek označíte se stisknutou klávesou Ctrl.
2. **"Align..."**: Hugin vyhledá společné (kontrolní) body, fotky zarovná a zobrazí náhled.
3. **"Create panorama..."**: zvolte formát, velikost a místo uložení. Doba výpočtu závisí na počtu a velikosti fotek, takže je někdy třeba obrnit se trpělivostí.

## Úprava projekce a ořez

Před uložením můžete panorama doladit v okně s náhledem:

* **"Projection"** mění způsob zobrazení. Pro širší panoramata se hodí válcová nebo ekvirektangulární projekce, pro užší záběry architektury přímočará.
* **"Move/Drag"** umožňuje obrázkem hýbat, a tím narovnat horizont či změnit zakřivení.
* **"Crop"** slouží k ořezu. Velice užitečná je volba "Autocrop", která panorama ořeže tak, aby na něm nezůstalo žádné nevyplněné místo.

## Ruční kontrolní body

Automatické hledání obstarává nástroj CPFind, který je součástí programu. Starší návody na instalaci doplňků typu autopano-sift-C už tedy nepotřebujete.

Selhat může u fotek s malým množstvím detailů, jako je obloha, sníh nebo mlha. V tom případě se v nabídce rozhraní přepněte z "Simple" na "Advanced" nebo "Expert" a na záložce "Control Points" vyberte na sousedních fotkách stejná místa ručně. Vybírejte body co nejvíce rozprostřené po celé ploše překryvu a vyhněte se pohybujícím se předmětům.

## Panorama v plné velikosti

Je-li výsledek menší, než čekáte, zkontrolujte rozměry při ukládání. Hugin může výstup zmenšovat, protože mírné zmenšení nebývá na kvalitě znát. Procento zmenšení změníte v nastavení programu ("File" -> "Preferences" -> "Assistant"). Chcete-li původní velikost, nastavte 100 %.

Pro další úpravy uložte panorama jako TIFF, pro web a sdílení stačí JPG.

<center><b><a href="../">Přehled technických článků</a></b></center>
