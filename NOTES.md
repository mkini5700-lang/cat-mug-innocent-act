# Notes — cat-mug-innocent-act

Bounty: "The Cat Clearly Did Not Knock Over That Mug"
(`u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22`).
Gate: `/output/entry.png`, whole PNG/JPEG, exactly 1024×1024, ≤ 1 MiB
(1,048,576 bytes). Judged on visual comedy: a house cat sitting calmly beside
a knocked-over coffee mug acting innocent, instant wordless storytelling,
innocent expression/body language, composition, craft.

Deliberately different from yesterday's similar-slug entry (photorealistic
chubby orange tabby on a bright morning kitchen counter, raised paw, wide
eyes at camera): different cat, setting, pose, and gag angle throughout.

## Variants (4 generated, kept outside this folder in `../cat-variants/`)

- **V1 `v1-tuxedo-sideeye.webp`** — black-and-white tuxedo cat on a living-room
  coffee table in warm evening light, body turned away from a tipped mug and a
  large glossy spill, white paws placed perfectly together, one coffee drip
  falling from the tip of its tail. Strong second gag layer (the tail betrays
  the alibi); expression a touch startled/wide-eyed.
- **V2 `v2-calico-desk.webp`** — calico cat bolt upright on a night desk,
  chin up, eyes pointedly on the ceiling (whistling-look), mug tipped onto
  blank papers. Funny posture, but darker, spill smaller, and a background
  poster carries gibberish pseudo-text. Weakest on cleanliness.
- **V3 `v3-black-grooming.webp`** — solid-black cat on a rug pointedly
  grooming a paw beside a low table with tipped mug, spill, and a trail of
  coffee paw prints leading to the cat. Good storytelling props, but licking
  the evidence reads guilty rather than innocent, and the table dominates.
- **V4 `v4-siamese-napkin.webp`** — Siamese cat sitting very neatly on a
  folded napkin, deliberately far from the tipped patterned mug and spill,
  wide blue eyes at camera. Clean and cute, napkin alibi works, but the
  wide-eyes-at-camera beat is closest to yesterday's entry.

## Blind pairwise scoring

Scored one-against-one on: innocence of expression/body language, instant
wordless read at thumbnail size, composition, craft/noise (gibberish text,
anatomy), distance from yesterday's entry.

- V1 vs V2 → **V1**: bigger spill, cleaner background, tail-drip gag; V2's
  poster gibberish and small spill lose.
- V3 vs V4 → **V4**: V4's prim innocence beats V3's guilty grooming; V3's paw
  prints are charming but undercut the "did not do it" act.
- V1 vs V4 (final) → **V1**: both read instantly, but V1 stacks two jokes —
  the pointedly turned-away body *and* the dripping tail tip — and its dark
  cat against the warm room pops harder at thumbnail size. V4 is a single
  (cute) beat.

Winner: **V1**.

## Iteration (1 genuine revision)

- **V5 `v5-v1-iteration.webp`** — edit of V1: head turned three-quarters away
  from the mug, chin lifted primly, half-lidded sideways side-eye at the
  camera instead of a straight-on wide-eyed stare; tail-tip coffee drip made
  slightly clearer; book/cloth clutter at bottom-right removed so the spill
  reads cleanly.
- V5 vs V1 → **V5**: the offended, pointedly-casual side-eye is funnier and
  more "clearly did not" than V1's startled stare, and it moves further from
  yesterday's wide-eyes composition. Chosen as final.

Total: 4 variants + 1 iteration = 5 images.

## Final image

`entry.png` is V5 converted to PNG at exactly 1024×1024. A straight PNG was
1,319,827 bytes (over the limit) and a 256-color palette version showed
visible banding in the lamp/window gradients, so the final uses a median
filter (noise reduction that preserves edges) plus 7-bit posterize before
PNG encoding: 856,393 bytes, truecolor RGB, no visible banding, gag intact.

## main.py

Written in full, then rewritten in full with genuine improvements (IDAT
requirement, bit-depth/color-type sanity, duplicate-IHDR and trailing-byte
checks, pid-unique scratch file with cleanup on failure, mode 0644 set before
the atomic `os.replace`, readback hash check). Reads `entry.png` beside the
script; no embedded base64.
