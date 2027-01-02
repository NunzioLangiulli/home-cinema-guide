# Atmos and other clips

> Clips by others for what our files don't cover: Dolby Atmos, DTS:X, trailers, and files at many data rates. Our own tests are explained in [Test files](../16-test-files.md); the labels in the [README](../../README.md#reliability-labels).

## What to do

1. **To test Atmos,** download the clip with the voices from Dolby, and play it like our files. The display of the soundbar must say *Dolby Atmos*.
2. **Or play an Atmos film** on Netflix or Apple TV: it tests the app too.
3. **For a format that is missing here,** look in the [last table](#formats-missing-from-our-pack).

## Atmos and DTS:X clips

**Dolby Atmos and DTS:X.** The good clips belong to Dolby and DTS, which don't let others hand them out. So here are the links:

| Format | Clip | How to get it |
|---|---|---|
| **Atmos** | [Voices that name each speaker, 1080p](https://ott.dolby.com/OnDelKits/DDP/Dolby_Digital_Plus_Online_Delivery_Kit_v1.4.1/Test_Signals/muxed_streams/MP4/Example/ChID_voices_1920x1080p_25fps_h265_6ch_640kbps_ddp_joc.mp4) (32 MB) · [the same in 720p](https://ott.dolby.com/OnDelKits/DDP/Dolby_Digital_Plus_Online_Delivery_Kit_v1.4.1/Test_Signals/muxed_streams/MP4/Example/ChID_voices_1280x720p_25fps_h264_6ch_640kbps_ddp_joc.mp4) (32 MB) | Direct download from Dolby |
| **Atmos, lip sync** | [Picture and sound together, 720p](https://ott.dolby.com/OnDelKits/DDP/Dolby_Digital_Plus_Online_Delivery_Kit_v1.4.1/Test_Signals/muxed_streams/MP4/Example/AVSync_1280x720p_25fps_h264_6ch_640kbps_ddp_joc.mp4) (15 MB) | Direct download from Dolby |
| **Atmos in TrueHD** | [Dolby trailers](https://www.demolandia.net/cinema/dolby-demo-trailers-hd.html): *Amaze*, *Audiosphere* | Choose the clip on the page of Demolandia |
| **DTS:X** | [DTS trailers](https://www.demolandia.net/cinema/dts-demo-trailers-hd.html): *DTS X Object Emulator* (101 MB), *DTS:X Out of the Box* | Choose the clip on the page of Demolandia |

⚠️ Dolby allows its clips only for your own tests, and not to be passed on ([license](https://ott.dolby.com/spott_releases/eula.html)). An Atmos film on Netflix or Apple TV works too.

**Can't we make our own Atmos?** ⚠️ Free programs can write it, but TVs and soundbars may refuse it. Real Atmos in Dolby Digital Plus carries a sort of signature, made with a secret key. Without it the author of one of these programs got silence from an iPhone ([JOCForge](https://github.com/chyinan/JOCForge)), and the author of another warns that Dolby's decoders play the objects only with that signature ([ICL Forge](https://github.com/iainchesworthlabs/iclforge)). A test that fails on a healthy soundbar is worse than no test.

## Other test clips

These are the collections most often used for such tests. ✅ Links checked on 1 January 2027. We did not test every file in them.

| Collection | What it has | Notes |
|---|---|---|
| [Kodi samples](https://kodi.wiki/view/Samples) | Nearly everything: Atmos, TrueHD 7.1, DTS-HD MA and HRA, DTS:X, HDR10+, Dolby Vision, VC-1, 3D | The reference list. Files are on Mega and Google Drive, collected by users; some come from discs |
| [Jellyfin test videos](https://repo.jellyfin.org/test-videos/) | H.264, HEVC, AV1, HDR10, HLG, Dolby Vision 5 and 8.1, from 3 Mbps up to very heavy 4K | The best for testing **how much data** a TV or box can take. Free license (CC BY-SA 4.0) |
| [Demolandia](https://www.demolandia.net/cinema.html) | The Dolby, DTS and THX trailers shown in cinemas and shops; [4K videos](https://www.demolandia.net/4k-video-test.html) of TV makers | Property of their owners |
| [FF Pictures](https://ff.de/hdr10plus-metadata-test/) | One minute of HDR10+ with exaggerated notes | The same idea as our A/B file, with real pictures |
| [Netflix Open Content](https://opencontent.netflix.com/) | Short films in HDR, Dolby Vision and Atmos, at studio quality | Free license (CC BY 4.0). Very large files, for experts |
| [Trinnov trailers](https://hub.trinnov.com/trailers) | Atmos, DTS:X and Auro-3D trailers | By a maker of cinema processors |
| [The Digital Theater](https://thedigitaltheater.com/) | Atmos, DTS:X and IMAX trailers | Run by enthusiasts |

## Formats missing from our pack

| Format | Where | What should appear |
|---|---|---|
| **Atmos in Dolby Digital Plus** | Dolby's clips [above](#atmos-and-dtsx-clips); Kodi samples, section on Atmos (*EAC3-JOC*) | *Dolby Atmos* |
| **Atmos in TrueHD** | Kodi samples or Demolandia (*Amaze*, *Audiosphere*) | *Dolby Atmos* or *Atmos/TrueHD* |
| **DTS-HD Master Audio, 7.1** | Kodi samples (*channel check*) | *DTS-HD MA* or *DTS-HD Master* |
| **DTS-HD High Resolution** | Kodi samples | *DTS-HD HRA* or *DTS-HD Hi Res* |
| **DTS:X** | Demolandia or Kodi samples (*object emulator*) | *DTS:X* |
