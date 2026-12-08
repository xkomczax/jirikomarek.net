---
layout: post
title: "How to fix DJI DNG vignetting and green cast in Capture One"
description: "DJI drone DNGs open in Capture One with dark corners and a green cast. Build a free LCC from DJI's own lens correction data and fix every raw in seconds."
published: true
date:     2026-12-08 12:00:00 +0000
image:    /img/previews/capture-one-dji-dng-vignetting-green-cast.webp

---

If you shoot raw on a DJI drone and edit in Capture One, you know the problem. The JPEG from the drone looks clean. The DNG from the same shot opens in Capture One with dark, greenish corners and a cold, muddy colour cast, and no lens profile to fix it. This guide shows why it happens and how to fix it properly: with a lens cast calibration (LCC) built from the correction data DJI already stores in every DNG. It takes about ten minutes to set up, needs no white card, and the result matches the drone's own JPEG.

I worked this out on a DJI Mini 3 Pro. Mini 3 Pro owners can [download a ready-made Capture One style](#quick-fix-for-the-dji-mini-3-pro-download-the-ready-made-style); for other DJI drones, the method and the free tool below make your own.

## Why DJI DNG files look wrong in Capture One
A small drone camera has a tiny lens and a very bright aperture, f/1.7 on the Mini 3 Pro. That combination produces strong light falloff towards the corners, and the falloff is not the same in every colour channel. DJI doesn't fix it in the raw data. Instead, every DNG carries a correction map, stored as a *GainMap opcode*, which is part of the DNG standard. It tells the raw converter how much to brighten each part of the frame, separately for red, green and blue.

Adobe Lightroom and Camera Raw read this map and apply it, so in Adobe software a DJI DNG looks close to the drone's JPEG. Capture One doesn't. Its own support article on [DJI drone support in Capture One](https://support.captureone.com/hc/en-us/articles/29049188614813-DJI-Drone-Support-in-Capture-One) confirms that it can't read the embedded correction. DJI drones also have no Capture One lens profile, so nothing else corrects the falloff.

Here is what the map in a Mini 3 Pro DNG looks like. The centre stays as it is, but the corners need up to 5.6× more brightness in the red channel and about 4.6–4.7× in green and blue:

<a href="/img/wiki/dji-capture-one/dji-dng-gain-map-lens-correction.webp" data-lightbox="story"><img src="/img/wiki/dji-capture-one/dji-dng-gain-map-lens-correction.webp" alt="DJI Mini 3 Pro DNG gain map: the lens correction DJI stores for the red, green and blue channels" loading="lazy"></a>

That is more than two stops of falloff, and because red is boosted the most, the uncorrected corners turn **green and cyan**. Without the map, this is what Capture One shows:

<a href="/img/wiki/dji-capture-one/dji-dng-capture-one-default-vignetting-green-cast.webp" data-lightbox="story"><img src="/img/wiki/dji-capture-one/dji-dng-capture-one-default-vignetting-green-cast.webp" alt="DJI Mini 3 Pro DNG in Capture One with default settings: dark corners, vignetting and a green colour cast" loading="lazy"></a>

## Why the usual workarounds fall short
The common advice in forums is one of these:

* **The Vignetting slider or Light Falloff in the Lens Correction tool.** They brighten the corners evenly in all three channels, so the green cast stays. The shape of the falloff doesn't match either.
* **A radial gradient mask with brightness and a colour shift.** It's slow, it needs adjusting for every photo, and it never quite blends.
* **A homemade LCC from a white card or a sheet of plastic held over the lens.** This is the right idea, but light leaks easily on a drone gimbal, and any unevenness in the card ends up in every photo.

The best LCC is one made from the exact correction DJI calculated for the lens, and that data is already sitting in your DNG files.

## Quick fix for the DJI Mini 3 Pro: download the ready-made style
If you fly a **DJI Mini 3 Pro and shoot in 48 MP mode**, you can skip the setup. I built the LCC from DJI's correction data and saved it with the right white balance as a Capture One style:

**[Download the DJI Mini 3 Pro Capture One style (ZIP, 15 KB)](/downloads/dji-mini-3-pro-48mp-capture-one-style.zip)**

1. Unzip it. Keep the `.costyle` and the `.lcc` file together in one folder, because the style needs both.
2. In Capture One choose **Adjustments › Styles › Import Styles and Style Brushes…** and select the `.costyle` file.
3. Select your DJI photos and choose **Adjustments › Styles › Custom Styles › DJI Mini 3 Pro 48MP – like JPEG (jirikomarek.net)**. If Capture One asks *Change the LCC Profile?*, click **Change**.

The style contains no personal data, and it works on photos from any Mini 3 Pro: Capture One matches the LCC by camera model, not by serial number. I tested it in Capture One 16. For the 12 MP mode or any other DJI drone, make your own LCC with the method below. It takes about ten minutes.

## The fix: an LCC built from DJI's own correction data
Capture One's LCC tool normally needs a photo of an evenly lit white surface. The trick is to *calculate* that photo instead of shooting it. Take the drone's correction map and work backwards: what would a perfectly even white surface look like through this lens, before correction? The result is a synthetic reference frame, as dark and green in the corners as a real one, but without dust, light leaks or a wrinkled card.

The whole process:

1. Make the reference DNG from one of your drone photos with a small free script.
2. Let Capture One build an LCC from it.
3. Correct the white balance.
4. Save both as a style and apply it to your DJI photos.

### Step 1: Make the reference DNG
Download the script: **[dji-lcc-reference.py](/downloads/dji-lcc-reference.py)**. It runs with Python 3 on macOS, Windows and Linux, and needs two libraries:

```
python3 -m pip install numpy tifffile
```

Then run it on any DNG straight from your drone. Pick one from the photo mode you want to correct (see the tips below):

```
python3 dji-lcc-reference.py DJI_0021.DNG
```

```
Camera:        DJI FC3582, 8064 x 6048
Correction:    1 gain map(s), up to 5.6x brighter in the corners
Removed:       GPS position, XMP (flight data), serial number
Written:       DJI_FC3582_8064x6048_LCC_reference.DNG
```

The script never changes your original file. It copies it, replaces the image data with the calculated flat field, and keeps the camera information Capture One needs to match the LCC to your drone. It also removes the GPS position, serial numbers and DJI flight data from the copy, so the reference file doesn't reveal where you flew. The file still contains the small preview image of the original photo, so pick a harmless shot if you plan to share it.

### Step 2: Create the LCC in Capture One
1. Import the reference DNG into Capture One like any other photo. It looks like a grey frame with dark, greenish corners, which is exactly what you want.
2. Select it and choose **Adjustments › Create LCC…**
3. Untick **Include Dust Removal Information** and **Include Wide Angle Lens Correction Data**, then click **Create**.

After a few seconds the reference frame turns perfectly even. On a 48 MP file, Capture One may take a minute or two the first time; let it finish. The LCC is now attached to this image, and you can see it in the **LCC** tool. If the tool isn't in your workspace, right-click a tool tab and add it with **Add Tool › LCC**. Leave **Color Cast** and **Uniform Light** ticked.

Keep this reference image in your catalog. If you ever need to rebuild the style, you'll need it again.

### Step 3: Fix the white balance
The LCC removes the falloff and the green edges, but it doesn't fix the overall colour. Capture One reads DJI's as-shot white balance noticeably cooler and greener than the drone's own JPEG. On the Mini 3 Pro, **Custom, 6000 K, Tint +2** gives almost the same look as the JPEG for daylight and golden-hour shots. Other DJI models may need different values: compare one DNG with its JPEG and adjust until they match.

Set this white balance on the reference image or on any DJI photo that already has the LCC applied.

### Step 4: Save it as a style
1. Select an image with both the LCC and the white balance applied.
2. Choose **Adjustments › Styles › Save Custom Style…**
3. Untick everything except **White Balance** and **LCC** (Profile, Color Cast, Uniform Light).
4. Name it, for example *DJI Mini 3 Pro – like JPEG*, and save.

Capture One warns that white balance and profile may not suit images of another type. That's fine: you'll only use this style on photos from this drone.

## Apply the style to your DJI photos
You can apply the style while importing or afterwards:

* **During import:** in the **Import Images** window, open **Adjustments › Styles** and choose your style. Capture One remembers this setting, so set it back to **None** before you import photos from your other cameras. The quickest way is **Reset Tool** in the Adjustments section's **⋯** menu.
* **After import:** select the DJI photos and choose **Adjustments › Styles › Custom Styles ›** your style. When Capture One asks *Change the LCC Profile?*, click **Change**.

The difference on the same DNG:

<a href="/img/wiki/dji-capture-one/dji-dng-capture-one-with-lcc-corrected.webp" data-lightbox="story"><img src="/img/wiki/dji-capture-one/dji-dng-capture-one-with-lcc-corrected.webp" alt="The same DJI DNG in Capture One with the LCC and white balance style: even brightness and no green cast" loading="lazy"></a>

The corners are as bright as the centre, the snow is white instead of cyan, and the colours match the drone's JPEG. Unlike the JPEG, though, you still have the full raw file to edit.

## Tips and limitations
* **One reference per drone and per photo mode.** The correction depends on the resolution. The Mini 3 Pro's 12 MP and 48 MP modes have different maps, so make a separate reference DNG and style for each mode you use, and the same goes for every drone.
* **Why not a camera default?** Capture One can save most tools as defaults for a camera model, but the LCC tool has no *Save as Defaults* option. A style is the only way to apply an LCC automatically.
* **White balance is fixed in the style.** That suits daylight and golden hour. For dusk, overcast or artificial light, adjust the white balance on the photo as you normally would.
* **Distortion is not included.** The Mini 3 Pro's DNGs have no distortion correction to copy (the correction is already zero), so nothing is lost there. If your drone shows barrel distortion, fix it with the *Distortion* slider in the Lens Correction tool.
* **Compressed DNGs aren't supported.** The script works with the uncompressed DNGs that most DJI drones write. If yours fails, it says why.

## FAQ: DJI DNG files in Capture One

### Does Capture One support DJI drones?
Yes, Capture One opens DNG files from DJI drones, including the Mini series, Air and Mavic models. What it doesn't support is the lens correction DJI embeds in those DNGs, and there are no DJI lens profiles. That is why DJI raws look darker in the corners and greener than in Lightroom or on the drone.

### What are DJI DNG files?
DNG (Digital Negative) is the open raw format that DJI drones use for raw photos. A DJI DNG holds the unprocessed sensor data, plus metadata such as the white balance, the colour profile and the lens correction map that this guide uses.

### Why does my DJI DNG look different from the JPEG?
The drone applies the lens correction, white balance and its own colour processing to the JPEG. The DNG contains the raw data, and the raw converter has to apply those steps. Capture One skips the lens correction, so the DNG looks darker in the corners and greener than the JPEG.

### Does Lightroom have the same problem?
Mostly not. Lightroom and Camera Raw read the correction map stored in DJI DNGs and apply it automatically. The colours can still differ from the JPEG, but the corners are corrected.

### Does this work for the DJI Mini 4 Pro, Air 3 or Mavic 3?
It should work for any DJI drone whose DNG files contain a GainMap correction, which is how DJI stores the lens correction. The script tells you if a file has none. I tested it on the Mini 3 Pro. If you try it on another drone, let me know how it went.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Does Capture One support DJI drones?",
      "acceptedAnswer": {"@type": "Answer", "text": "Yes, Capture One opens DNG files from DJI drones, including the Mini series, Air and Mavic models. What it doesn't support is the lens correction DJI embeds in those DNGs, and there are no DJI lens profiles. That is why DJI raws look darker in the corners and greener than in Lightroom or on the drone."}
    },
    {
      "@type": "Question",
      "name": "What are DJI DNG files?",
      "acceptedAnswer": {"@type": "Answer", "text": "DNG (Digital Negative) is the open raw format that DJI drones use for raw photos. A DJI DNG holds the unprocessed sensor data, plus metadata such as the white balance, the colour profile and the lens correction map."}
    },
    {
      "@type": "Question",
      "name": "Why does my DJI DNG look different from the JPEG?",
      "acceptedAnswer": {"@type": "Answer", "text": "The drone applies the lens correction, white balance and its own colour processing to the JPEG. The DNG contains the raw data, and the raw converter has to apply those steps. Capture One skips the lens correction, so the DNG looks darker in the corners and greener than the JPEG."}
    },
    {
      "@type": "Question",
      "name": "Does Lightroom have the same problem?",
      "acceptedAnswer": {"@type": "Answer", "text": "Mostly not. Lightroom and Camera Raw read the correction map stored in DJI DNGs and apply it automatically. The colours can still differ from the JPEG, but the corners are corrected."}
    },
    {
      "@type": "Question",
      "name": "Does this work for the DJI Mini 4 Pro, Air 3 or Mavic 3?",
      "acceptedAnswer": {"@type": "Answer", "text": "It should work for any DJI drone whose DNG files contain a GainMap correction, which is how DJI stores the lens correction. The script tells you if a file has none. It was tested on the DJI Mini 3 Pro."}
    }
  ]
}
</script>

## Conclusion
Capture One is an excellent raw editor, but out of the box it treats DJI DNG files badly: dark corners, a green cast, and no lens profile to fix them. The drone already knows the right correction, though. Turn DJI's correction map into a reference frame, let Capture One build an LCC from it, add a white balance that matches the JPEG, and save both as a style. From then on, every DJI raw opens even and clean, and you keep all the latitude of the raw file.
