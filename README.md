# The Shunga–Indo-Greek Wars

[![Two rival leaders at sunset above the armies in the river valley](covers/Shunga_YouTube_Thumbnail.jpg)](Shunga_Indo_Greek/Scenes.jpg)

A vertical historical documentary about the struggle for northern India, from the end of Mauryan rule to the legacy of the Shungas and the Indo-Greek kingdoms. The film pairs painted reconstructions with animated maps and distinguishes reported campaigns from territorial control.

**2 minutes 58.800 seconds · 1080 × 1920 · 30 fps · English narration and captions**

[View all 35 scenes](Shunga_Indo_Greek/Scenes.jpg) · [Read the subtitles](Shunga_Indo_Greek/English.srt) · [Historical sources](Shunga_Indo_Greek/HISTORICAL_DOSSIER.md) · [Quality checks](Shunga_Indo_Greek/QA.md)

## Watch the exported film

Clone this repository or download and extract the full ZIP. In the top-level folder, run the following command with Python 3.8 or newer.

```sh
python restore_video.py
```

Open **Shunga_Indo_Greek_Final.mp4** in a video player. The script joins the 28 parts in [master](master/) and checks the movie against the SHA-256 value recorded in the QA report. It uses the Python standard library and requires no rendering or network access. The restored file is 165,097,800 bytes.

## Edit the documentary

The [project guide](Shunga_Indo_Greek/README.md) covers the render commands, fonts, map workflow and audio. Work inside the **Shunga_Indo_Greek** directory to run the film scripts. The included map plates let you render the edit without installing QGIS.

| Material | Files |
| --- | --- |
| Edit | [Scene timings](Shunga_Indo_Greek/Scene-timing.csv), [shot list](Shunga_Indo_Greek/sequence.py), [renderer](Shunga_Indo_Greek/render.py) |
| Artwork | [20 clean paintings](Shunga_Indo_Greek/art/), [widescreen thumbnail](covers/Shunga_YouTube_Thumbnail.jpg), [Shorts cover](covers/Shunga_Shorts_Cover.jpg) |
| Maps | [Frontier](Shunga_Indo_Greek/Frontier.qgz), [Successors](Shunga_Indo_Greek/Successors.qgz), [geographic data](Shunga_Indo_Greek/geo/), [rendered plates](Shunga_Indo_Greek/plates/) |
| Sound | [Approved mix](Shunga_Indo_Greek/ApprovedTrack.m4a), [narration, score and effects](Shunga_Indo_Greek/stems/), [cue list](Shunga_Indo_Greek/mix.json) |

The two closing maps compare reach across different reigns. The Sindhu encounter uses an unlocated diagram because the river identification is disputed. The portraits and scenes are artistic interpretations.
