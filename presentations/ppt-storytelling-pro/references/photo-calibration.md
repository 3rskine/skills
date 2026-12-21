[English](photo-calibration.md) · [繁體中文](photo-calibration.zh-TW.md)

# Calibrate contextual photos

Use the actual slide export. Keep text and evidence out of sampled regions. Work in a private study folder. Run with Python 3.10+ and NumPy, Pillow and SciPy installed.

    python scripts/calibrate_photo.py study/jobs.json -o study/report.json
    python tests/test_photo.py

The example below describes a horizontal boundary at y=180. Replace coordinates after viewing the image. Paths are relative to the JSON file. One object per reference or treatment.

```json
[
 {
  "image": "reference.png",
  "regions": {
   "left": [10,20,90,45]
  },
  "probes": [
   ["edge",80,180,0,45,20],
   ["edge",200,180,0,45,20],
   ["edge",320,180,0,45,20]
  ]
 },
 {
  "image": "render.png",
  "untinted": "base.png",
  "tint": "172326",
  "foreground": "FFFFFF",
  "regions": {
   "left": [10,20,90,45]
  },
  "probes": [
   ["edge",80,180,0,45,20],
   ["edge",200,180,0,45,20],
   ["edge",320,180,0,45,20]
  ]
 }
]
```

1. Export opaque sRGB PNGs at a common width. Record crop, slide dimensions, tint, radius and renderer. The foreground field is the intended text color. Use it on the background underneath the text, exported with the text hidden. Sample separate left, subject and highlight rectangles [x,y,width,height] from the top left. Report linear relative luminance Y (sRGB decoded, weights .2126/.7152/.0722, 5th/50th/95th percentiles), encoded 8-bit luma median and local minimum/5th percentile contrast ratio. Check the actual glyph area. Aim for 4.5:1 for ordinary and 3:1 for large text. Do not infer accessibility from a few patches.
2. Probe at least three independent high-contrast edges. An edge takes center x,y, slope dy/dx, vertical half-height and horizontal half-width. Avoid near-vertical lines. A disc takes x,y, window radius and estimated object radius, e.g. ["disc",120,90,44,30]. Include both plateaus, avoid adjacent objects. The fit uses a Gaussian-blurred step or circular disc plus local plane. Reject weak contrast (<10 levels), bound hits on geometry or blur, and residual RMS ≥15% of amplitude. Check locations and spread manually. If less than three pass, replace samples or report unknown. Never invent precision on textureless slides.
3. Match median sigma divided by canvas width. For example 11.45 px at 2031 px gives 0.00564, about 10.8 px at 1920. Enter target_sigma_width only when derived for this reference. Compare several exported radii at fixed tint using the same probes. Match within the observed spread, then vary tint and remeasure. A PowerPoint point is not Gaussian sigma. Different surfaces can have different focus.
4. Opacity a and transparency 1−a are fractions. For known uniform tint T, fit output ≈ (1−a) base + a T in encoded RGB using the median per-pixel projection. Provide untinted and tint only with identical crop, blur, dimensions and rendering. Omit both for an unpaired screenshot. A lone screenshot cannot identify alpha. At least 64 pixels with RGB distance >25 are needed. RMS >3 or p90−p10 >.08 rejects the uniform fit. Sample gradients separately. Treat weak or conflicting results as unknown.
5. Optionally supply pptx, part (slide XML suffix, not display order) and shape_id (cNvPr id) for direct solid sRGB fills. Compare declared alpha with estimates. A >3 percentage point gap or tint mismatch flags a review. Disable inherited shadows and stacked effects, check registration and re-export. A dark-tint test returned 73% instead of 62% until the shadow was disabled. Keep the declared setting and rendered estimate distinct.
6. Save jobs, results, rejected probes, the selected render and a plain control. Compare the real foreground in grayscale and at thumbnail and full sizes before acceptance. A numeric match alone is insufficient.
