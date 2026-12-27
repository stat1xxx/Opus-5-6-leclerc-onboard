# code

| File | What it does |
|---|---|
| `recolor.py` | palette pass: HUD greens → cyan (hue 58–83, saturation > 50); amber, red and the footage left as they are |
| `watermark.png` | the 0x_stat1x mark, overlaid top-left |

```bash
python code/recolor.py test frame.png
python code/recolor.py run
ffmpeg -i v.mp4 -i code/watermark.png -filter_complex overlay=0:0 out.mp4
```
