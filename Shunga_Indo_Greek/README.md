# The Shunga–Indo-Greek Wars
## Expanded vertical edition

Open **Scenes.jpg** to review all 35 scenes in reading order. **Scene-timing.csv** gives the frame boundaries, overlapping narration and sound cues for each shot. **QA.md** identifies the delivered MP4. Extract the full folder before editing.

### Picture and sound

- **art/** contains the 12 original ChatGPT ImageGen paintings and eight additional compositions numbered 13 through 20. The images are clean source art. The 1080 × 1920 film crops each source individually and applies slow camera moves. These are imagined scenes. The opening pairs two symbolic figures, and the two courts in painting 08 occupy separate scenes within the illustration.
- **sequence.py** sets scene timing, camera arguments and titles. Positive numbers select paintings. Negative numbers select map scenes. **film.py** controls the animated geography, markers, camera and artwork positioning. **render.py** handles type, transitions, burned captions, the progress line and export.
- **English.srt** is the original subtitle track. Disable any player option that loads it alongside the burned captions.
- **ApprovedTrack.m4a** is the original mix used in the MP4. **stems/** holds losslessly compressed editing tracks. **mix.json** records the source mix cues. The stems are for remixing. The approved track already includes final mastering.

### Rebuild on Windows

Use Python with NumPy, Pillow and opencv-python. Install FFmpeg and ffprobe on the path. Fonts are local to the computer. Garamond Bold and Georgia Bold and Italic are required. The font loader in markers.py uses this workstation’s Open Sans Bold file with Segoe UI Bold as the fallback. For identical text metrics on a different machine, point its font function at your local Open Sans Bold file.

From the extracted directory, run these commands with a fresh output name.

```powershell
python render.py
python render.py Review.mp4
python verify.py Review.mp4
```

The first command regenerates the scene sheet and timing table. The last command replaces QA.md with the measurements for the new render. The export refuses to overwrite an existing MP4.

### Maps

Open **Frontier.qgz** or **Successors.qgz** in QGIS. Turn on one political phase at a time. The two projects share editable WGS84 features and Natural Earth terrain, rivers and coasts in **geo/**. The movie renderer reads the supplied georeferenced JPEGs in **plates/**. Those files allow a full render without QGIS. After changing geographic shapes, run **atlas.py** in a QGIS Python environment on a working copy to regenerate plates and both projects. Keep backups of manual QGIS style changes. Move the city and route coordinates in **regions.py** as well if changing location anchors in QGIS.

The original historical dossier documents the first cut and its sources. For this edition, rust represents the Shungas and teal the Indo-Greek kingdoms. Eight new paintings extend the earlier set. The separate comparison views use the two supplied maps as guides to the outer envelopes. The hatching indicates uncertainty. Sagala is not treated as a secure Shunga centre. Patala is placed approximately in the lower Indus region. The Sindhu scene is a diagram without a geographic pin. No illustration claims to show an authenticated likeness or exact ancient lettering.
