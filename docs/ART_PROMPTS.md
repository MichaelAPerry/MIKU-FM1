# Miku-FM 1.0 art

Made with Google Nano Banana 3. This is free, non-commercial Hatsune Miku fan art under the
[Piapro Character License](../LICENSING.md). © Crypton Future Media, INC. www.piapro.net

The first brief used the earlier face sheet and icon. The selected [reference](../assets/singer/reference.webp)
sets the face, headset, pink-tipped twin tails and keyboard collar for the production sheets.
The earlier SUMMER BEAT sheet was excluded. The separately packed stage effects are unchanged.

## Packing and checking

1. ORIGINAL uses a 4 × 3 face sheet and a 4 × 2 dance sheet. The [other sheets](../assets/singer/outfits/manifest.json)
   combine the rows on a single 4 × 5 grid. Read the explicit boundaries before removing the margins.
2. Register the portraits, align feet, filter with alpha and reduce the result to RGB565 palettes with a transparent index.
   Keep the neutral face outside the expression box. Frame 7 of the dance is the bow.
3. The shared mouths are pixel patterns in the ORIGINAL palette. Remove neutral lip pixels at each outfit's anchor.
   Check the whole visible footprint against that portrait's skin. [Review sheet](evidence/mouths/approval_sheet.png).
4. Decode the firmware headers for the companion and compare all retained expressions and poses
   against the same sources packed before aliasing vowel frames. Keep the [saved order](NEXTGEN_WARDROBE.md).

Run from the repository root with the dependencies in `tools/requirements-dev.txt`.

```sh
python3 tools/sprite_pack.py
python3 tools/sprite_pack.py --preview
python3 tools/sprite_compact.py
python3 tools/wardrobe_pack.py
python3 tools/mouth_pack.py
python3 tools/export_companion_art.py
python3 tools/check_sheet.py
python3 tests/test_sprite_identity.py
```

## Production prompts

<details>
<summary>Reference</summary>

Unofficial free non-commercial Hatsune Miku fan art. She is sixteen. Wholesome, fully clothed, opaque
layers, high neckline, torso completely covered even when arms are raised, full-length opaque leggings
and closed shoes. No swimwear, revealing cuts, suggestive gestures or camera angles. Straight-on eye-
level view. No writing, logos or labels. Design a fresh and exceptionally appealing model sheet of
Hatsune Miku for a tiny handheld synthesizer. Use the portraits for her identity and colours. Exactly
three drawings on a plain ivory background side by side: front full body, three-quarter full body, large
front face close-up. Leave clear space around each, show both shoes. Make her a charming super-deformed
anime singer, only two and a half heads tall (head occupies 40 percent of figure height), compact and
playful, simple closed mitten-like gloved fists on hips, small boots, stance with rhythmic bounce, very
large sparkling eyes with dark lash lines and upward tilted corners, round cheeks, thick graphic
outlines, large blocks of saturated ocean teal and deep ink shadows, pink tipped twin tails with dynamic
curled ends, a confident happy expression, big head, expressive face, warm smile. Clean cel art with a
strong deep midnight blue contour, confident simple shapes and two flat shades per material. Large
luminous turquoise eyes with navy upper lashes, brilliant ivory catchlights, bold irises, subtle coral
blush, peach skin with a clear area around the mouth. Swept asymmetric bangs, single curved forelock,
precisely two high turquoise twin tails curving down with broad coral pink tips, navy headset with pink
rings, white ribbons and a small mic to the side clear of cheek centre. Give each lock a distinctive
simple silhouette readable at 61x71 pixels. A long tailored white concert tunic with navy side panels, a
thin coral-pink seam and a little piano-key motif on the high collar, long fitted navy sleeves with
white cuffs, opaque dark navy leggings, white and teal ankle boots.

</details>

<details>
<summary>ORIGINAL portraits</summary>

Unofficial free non-commercial Hatsune Miku fan art. She is sixteen. Wholesome, fully clothed, opaque
layers, high neckline, torso completely covered even when arms are raised, full-length opaque leggings
and closed shoes. No swimwear, revealing cuts, suggestive gestures or camera angles. Straight-on eye-
level view. No writing, logos or labels. Follow this new reference exactly for her face, hairstyle,
proportions and headset. Place the mic well to the side of her cheek. Avoid tiny noise, stray pixels and
disconnected decorations. A long tailored white concert tunic with navy side panels, a thin coral-pink
seam and a little piano-key motif on the high collar, long fitted navy sleeves with white cuffs, opaque
dark navy leggings, white and teal ankle boots. Use crisp chunky 90x90 pixel art per cell. Use clean
square pixel clusters, flat colours, two tones per material, at most fifteen visible colours in each of
the portrait and body sets. No gradients, antialiasing, cast shadows, glow, scenery, lettering, logos,
numbers or grid lines. Use a solid pure #FF00FF background and empty gutters all around every figure. No
magenta in the figure. Arrange exactly FOUR equal columns by THREE equal rows, twelve portraits. The top
three rows are centred head and shoulder portraits. Keep eyes, jaw, lip centre, hair and shoulders
registered. Leave flat skin around the mouth. Row one from left to right is neutral closed lips, blink,
open A, wide I. Row two is small rounded U, smiling open E, round O, closed N. Row three is joyful
closed crescent eyes and big smile, surprised wide eyes and small O mouth, head tilted left, head tilted
right. Fill each square with one large head, just the top of the collar and the shoulders, trailing hair
cropped at the bottom, equal framing, wide flat peach area for lips below eyes. Centre lip mark tiny and
dark on neutral. Four portraits per row. Bolder eyes than the reference, larger glowing cyan irises with
clear white highlights, thick dark navy lashes, strong contrast and vivid saturated turquoise hair. Bold
dark two-pixel neutral smile. Keep microphone off the skin, just to side of her face. Wide chin. Use
very clean large pixel clusters, no texture. Crop tightly to bring the eyes closer to the viewer.

</details>

<details>
<summary>ORIGINAL dance</summary>

Unofficial free non-commercial Hatsune Miku fan art. She is sixteen. Wholesome, fully clothed, opaque
layers, high neckline, torso completely covered even when arms are raised, full-length opaque leggings
and closed shoes. No swimwear, revealing cuts, suggestive gestures or camera angles. Straight-on eye-
level view. No writing, logos or labels. Follow this new reference exactly for her face, hairstyle,
proportions and headset. Place the mic well to the side of her cheek. Avoid tiny noise, stray pixels and
disconnected decorations. A long tailored white concert tunic with navy side panels, a thin coral-pink
seam and a little piano-key motif on the high collar, long fitted navy sleeves with white cuffs, opaque
dark navy leggings, white and teal ankle boots. Draw chunky 61x71 pixel art per cell. Use clean square
pixel clusters, flat colours, two tones per material, at most fifteen visible colours in each of the
portrait and body sets. No gradients, antialiasing, cast shadows, glow, scenery, lettering, logos,
numbers or grid lines. Use a solid pure #FF00FF background and empty gutters all around every figure. No
magenta in the figure. Exactly FOUR equal columns and TWO equal rows, eight separate full body sprites.
Both rows show the same compact chibi dancer from crown to soles, feet on one common line, no stray
pixels below. Leave both shoes visible. Keep even the widest silhouette narrower than its height and fit
every fingertip and hair tip inside its own cell. First row is four distinct beats of a gentle sway,
centre, left, centre with bent knees, right. Second row is sing with left hand out, sing with right hand
out, arms raised in celebration, then a polite lower bow. Short curved tails framing the body. Big
faces. Both hands ALWAYS in solid WHITE mittens, simple closed mitten fists only. Keep white mittens
visible in all eight drawings. Exaggerate the lean on both side steps, much deeper bow. Very chunky
shading and thick navy outline, consistent bold black eyes and big white highlights. No tiny hatching or
dithering. No props or floating marks.

</details>

<details>
<summary>ENCORE</summary>

Draw one 1K, 4:5 portrait sprite sheet for an unofficial, free, non-commercial Hatsune Miku fan project.
Match the same kind, youthful face, turquoise eyes, dark navy pixel outline, swept fringe, high
turquoise twin tails with pink tips and small headset in the reference. She is sixteen. Wholesome, fully
clothed, opaque layers, high neckline, torso covered to the waist and beyond, comfortable stage clothes
and closed shoes in every pose. No swimwear, revealing cuts, suggestive gestures or camera angles.
Straight-on eye-level view. Use clean square pixel clusters, flat colours, two tones per material, at
most fifteen visible colours in each of the portrait and body sets. No gradients, antialiasing, cast
shadows, glow, scenery, lettering, logos, numbers or grid lines. Use a solid pure #FF00FF background and
empty gutters all around every figure. No magenta in the figure. Arrange exactly four equal columns and
five equal rows, twenty cells. Leave at least eight source pixels clear on each side at 1K. Use one
costume and face throughout. The top three rows are centred head and shoulder portraits. Keep eyes, jaw,
lip centre, hair and shoulders registered. Leave flat skin around the mouth. Row one from left to right
is neutral closed lips, blink, open A, wide I. Row two is small rounded U, smiling open E, round O,
closed N. Row three is happy, surprised, head tilted left, head tilted right. Rows four and five show
the same compact chibi dancer from crown to soles, feet on one common line, no stray pixels below. Leave
both shoes visible. Keep even the widest silhouette narrower than its height and fit every fingertip and
hair tip inside its own cell. Row four is four distinct beats of a gentle sway, centre, left, centre
with bent knees, right. Row five is sing with left hand out, sing with right hand out, arms raised in
celebration, then a polite lower bow. Follow this new reference exactly for her face, hairstyle,
proportions and headset. Place the mic well to the side of her cheek. Avoid tiny noise, stray pixels and
disconnected decorations. Her costume throughout this sheet is a navy double-breasted concert jacket
with gold buttons, coral piping, white trousers and tall white boots, yellow ribbon at the collar. Keep
the twin tails curving down close to the legs. No props. Bold dark eye outlines, clear white
catchlights. Keep mic outside the cheek. Big happy closed crescent eyes for happy portrait, tiny pupils
for surprised. Tiny centered lip mark on flat peach skin. Both hands always simple matching rounded
gloves. Compact 2.5 heads tall. Alternate dramatic left and right sways. Make last bow shorter than all
other poses. No handheld microphones. No props. Preserve curved forelock above bangs and white hair
ribbons. Draw the two tails narrow and close to her body falling vertically beside the elbows. COSTUME
CHANGE to navy parade jacket with brass buttons and gold epaulettes and white trousers throughout. NO
piano keys or white tunic.

</details>

<details>
<summary>OFF DUTY</summary>

Draw one 1K, 4:5 portrait sprite sheet for an unofficial, free, non-commercial Hatsune Miku fan project.
Match the same kind, youthful face, turquoise eyes, dark navy pixel outline, swept fringe, high
turquoise twin tails with pink tips and small headset in the reference. She is sixteen. Wholesome, fully
clothed, opaque layers, high neckline, torso covered to the waist and beyond, comfortable stage clothes
and closed shoes in every pose. No swimwear, revealing cuts, suggestive gestures or camera angles.
Straight-on eye-level view. Use clean square pixel clusters, flat colours, two tones per material, at
most fifteen visible colours in each of the portrait and body sets. No gradients, antialiasing, cast
shadows, glow, scenery, lettering, logos, numbers or grid lines. Use a solid pure #FF00FF background and
empty gutters all around every figure. No magenta in the figure. Arrange exactly four equal columns and
five equal rows, twenty cells. Leave at least eight source pixels clear on each side at 1K. Use one
costume and face throughout. The top three rows are centred head and shoulder portraits. Keep eyes, jaw,
lip centre, hair and shoulders registered. Leave flat skin around the mouth. Row one from left to right
is neutral closed lips, blink, open A, wide I. Row two is small rounded U, smiling open E, round O,
closed N. Row three is happy, surprised, head tilted left, head tilted right. Rows four and five show
the same compact chibi dancer from crown to soles, feet on one common line, no stray pixels below. Leave
both shoes visible. Keep even the widest silhouette narrower than its height and fit every fingertip and
hair tip inside its own cell. Row four is four distinct beats of a gentle sway, centre, left, centre
with bent knees, right. Row five is sing with left hand out, sing with right hand out, arms raised in
celebration, then a polite lower bow. Follow this new reference exactly for her face, hairstyle,
proportions and headset. Place the mic well to the side of her cheek. Avoid tiny noise, stray pixels and
disconnected decorations. Her costume throughout this sheet is a oversized mint hoodie, navy
drawstrings, roomy charcoal joggers, coral trainers, hood down. Keep the twin tails curving down close
to the legs. No props. Bold dark eye outlines, clear white catchlights. Keep mic outside the cheek. Big
happy closed crescent eyes for happy portrait, tiny pupils for surprised. Tiny centered lip mark on flat
peach skin. Both hands always simple matching rounded gloves. Compact 2.5 heads tall. Alternate dramatic
left and right sways. Make last bow shorter than all other poses. No handheld microphones. No props.
Preserve curved forelock above bangs and white hair ribbons. Draw the two tails narrow and close to her
body falling vertically beside the elbows. NEW relaxed hoodie in all cells with high mint collar and
hood down. No reference outfit. Equal rows with generous magenta gutters.

</details>

<details>
<summary>RETRO WAVE</summary>

Draw one 1K, 4:5 portrait sprite sheet for an unofficial, free, non-commercial Hatsune Miku fan project.
Match the same kind, youthful face, turquoise eyes, dark navy pixel outline, swept fringe, high
turquoise twin tails with pink tips and small headset in the reference. She is sixteen. Wholesome, fully
clothed, opaque layers, high neckline, torso covered to the waist and beyond, comfortable stage clothes
and closed shoes in every pose. No swimwear, revealing cuts, suggestive gestures or camera angles.
Straight-on eye-level view. Use clean square pixel clusters, flat colours, two tones per material, at
most fifteen visible colours in each of the portrait and body sets. No gradients, antialiasing, cast
shadows, glow, scenery, lettering, logos, numbers or grid lines. Use a solid pure #FF00FF background and
empty gutters all around every figure. No magenta in the figure. Arrange exactly four equal columns and
five equal rows, twenty cells. Leave at least eight source pixels clear on each side at 1K. Use one
costume and face throughout. The top three rows are centred head and shoulder portraits. Keep eyes, jaw,
lip centre, hair and shoulders registered. Leave flat skin around the mouth. Row one from left to right
is neutral closed lips, blink, open A, wide I. Row two is small rounded U, smiling open E, round O,
closed N. Row three is happy, surprised, head tilted left, head tilted right. Rows four and five show
the same compact chibi dancer from crown to soles, feet on one common line, no stray pixels below. Leave
both shoes visible. Keep even the widest silhouette narrower than its height and fit every fingertip and
hair tip inside its own cell. Row four is four distinct beats of a gentle sway, centre, left, centre
with bent knees, right. Row five is sing with left hand out, sing with right hand out, arms raised in
celebration, then a polite lower bow. Follow this new reference exactly for her face, hairstyle,
proportions and headset. Place the mic well to the side of her cheek. Avoid tiny noise, stray pixels and
disconnected decorations. Her costume throughout this sheet is a coral and cyan colour-block warm-up
jacket with a golden chevron, purple track pants and white sneakers. Keep the twin tails curving down
close to the legs. No props. Bold dark eye outlines, clear white catchlights. Keep mic outside the
cheek. Big happy closed crescent eyes for happy portrait, tiny pupils for surprised. Tiny centered lip
mark on flat peach skin. Both hands always simple matching rounded gloves. Compact 2.5 heads tall.
Alternate dramatic left and right sways. Make last bow shorter than all other poses. No handheld
microphones. No props. Preserve curved forelock above bangs and white hair ribbons. Draw the two tails
narrow and close to her body falling vertically beside the elbows. COSTUME CHANGE coral tracksuit,
golden chevron and violet track pants in all cells. No keyboard collar. Thick white mittens always
covering both hands.

</details>

<details>
<summary>PRISM</summary>

Draw one 1K, 4:5 portrait sprite sheet for an unofficial, free, non-commercial Hatsune Miku fan project.
Match the same kind, youthful face, turquoise eyes, dark navy pixel outline, swept fringe, high
turquoise twin tails with pink tips and small headset in the reference. She is sixteen. Wholesome, fully
clothed, opaque layers, high neckline, torso covered to the waist and beyond, comfortable stage clothes
and closed shoes in every pose. No swimwear, revealing cuts, suggestive gestures or camera angles.
Straight-on eye-level view. Use clean square pixel clusters, flat colours, two tones per material, at
most fifteen visible colours in each of the portrait and body sets. No gradients, antialiasing, cast
shadows, glow, scenery, lettering, logos, numbers or grid lines. Use a solid pure #FF00FF background and
empty gutters all around every figure. No magenta in the figure. Arrange exactly four equal columns and
five equal rows, twenty cells. Leave at least eight source pixels clear on each side at 1K. Use one
costume and face throughout. The top three rows are centred head and shoulder portraits. Keep eyes, jaw,
lip centre, hair and shoulders registered. Leave flat skin around the mouth. Row one from left to right
is neutral closed lips, blink, open A, wide I. Row two is small rounded U, smiling open E, round O,
closed N. Row three is happy, surprised, head tilted left, head tilted right. Rows four and five show
the same compact chibi dancer from crown to soles, feet on one common line, no stray pixels below. Leave
both shoes visible. Keep even the widest silhouette narrower than its height and fit every fingertip and
hair tip inside its own cell. Row four is four distinct beats of a gentle sway, centre, left, centre
with bent knees, right. Row five is sing with left hand out, sing with right hand out, arms raised in
celebration, then a polite lower bow. Follow this new reference exactly for her face, hairstyle,
proportions and headset. Place the mic well to the side of her cheek. Avoid tiny noise, stray pixels and
disconnected decorations. Her costume throughout this sheet is a white and lavender angular panelled
high-neck tunic, sky-blue sash, violet leggings and lilac boots. Keep the twin tails curving down close
to the legs. No props. Bold dark eye outlines, clear white catchlights. Keep mic outside the cheek. Big
happy closed crescent eyes for happy portrait, tiny pupils for surprised. Tiny centered lip mark on flat
peach skin. Both hands always simple matching rounded gloves. Compact 2.5 heads tall. Alternate dramatic
left and right sways. Make last bow shorter than all other poses. No handheld microphones. No props.
Preserve curved forelock above bangs and white hair ribbons. Draw the two tails narrow and close to her
body falling vertically beside the elbows. CHANGE COSTUME to a lavender long sleeved opaque coat with
big sky blue diamonds, high collar, lavender mittens, dark trousers and chunky lilac boots. Shoulders
completely covered in lavender sleeves in every single picture. Round U lips in row 2 column 1.

</details>

<details>
<summary>NEON PUNK</summary>

Draw one 1K, 4:5 portrait sprite sheet for an unofficial, free, non-commercial Hatsune Miku fan project.
Match the same kind, youthful face, turquoise eyes, dark navy pixel outline, swept fringe, high
turquoise twin tails with pink tips and small headset in the reference. She is sixteen. Wholesome, fully
clothed, opaque layers, high neckline, torso covered to the waist and beyond, comfortable stage clothes
and closed shoes in every pose. No swimwear, revealing cuts, suggestive gestures or camera angles.
Straight-on eye-level view. Use clean square pixel clusters, flat colours, two tones per material, at
most fifteen visible colours in each of the portrait and body sets. No gradients, antialiasing, cast
shadows, glow, scenery, lettering, logos, numbers or grid lines. Use a solid pure #FF00FF background and
empty gutters all around every figure. No magenta in the figure. Arrange exactly four equal columns and
five equal rows, twenty cells. Leave at least eight source pixels clear on each side at 1K. Use one
costume and face throughout. The top three rows are centred head and shoulder portraits. Keep eyes, jaw,
lip centre, hair and shoulders registered. Leave flat skin around the mouth. Row one from left to right
is neutral closed lips, blink, open A, wide I. Row two is small rounded U, smiling open E, round O,
closed N. Row three is happy, surprised, head tilted left, head tilted right. Rows four and five show
the same compact chibi dancer from crown to soles, feet on one common line, no stray pixels below. Leave
both shoes visible. Keep even the widest silhouette narrower than its height and fit every fingertip and
hair tip inside its own cell. Row four is four distinct beats of a gentle sway, centre, left, centre
with bent knees, right. Row five is sing with left hand out, sing with right hand out, arms raised in
celebration, then a polite lower bow. Follow this new reference exactly for her face, hairstyle,
proportions and headset. Place the mic well to the side of her cheek. Avoid tiny noise, stray pixels and
disconnected decorations. Give her a zipped graphite track jacket over a high collar, violet cargo
trousers and black platform sneakers. Add bright mint piping to the cuffs and outer seams, cream soles
and one coral headset clip. Use a thin pale edge inside the dark silhouette to separate the arms and
shoes from a dark stage. Keep the confident wide stance, face unobstructed, both knees readable, and the
raised hands just inside the tips of her hair. Bold dark eye outlines, clear white catchlights. Keep mic
outside the cheek. Big happy closed crescent eyes for happy portrait, tiny pupils for surprised. Tiny
centered lip mark on flat peach skin. Both hands always simple matching rounded gloves. Compact 2.5
heads tall. Alternate dramatic left and right sways. Make last bow shorter than all other poses. No
handheld microphones. No props. Preserve curved forelock above bangs and white hair ribbons. Draw the
two tails narrow and close to her body falling vertically beside the elbows. COMPLETE COSTUME CHANGE in
all 20 drawings including portraits. BLACK jacket with vivid lime diagonal lightning stripe across the
chest, violet trousers and black shoes with lime soles. No white tunic, no piano keys.

</details>

<details>
<summary>CITY BEAT</summary>

Draw one 1K, 4:5 portrait sprite sheet for an unofficial, free, non-commercial Hatsune Miku fan project.
Match the same kind, youthful face, turquoise eyes, dark navy pixel outline, swept fringe, high
turquoise twin tails with pink tips and small headset in the reference. She is sixteen. Wholesome, fully
clothed, opaque layers, high neckline, torso covered to the waist and beyond, comfortable stage clothes
and closed shoes in every pose. No swimwear, revealing cuts, suggestive gestures or camera angles.
Straight-on eye-level view. Use clean square pixel clusters, flat colours, two tones per material, at
most fifteen visible colours in each of the portrait and body sets. No gradients, antialiasing, cast
shadows, glow, scenery, lettering, logos, numbers or grid lines. Use a solid pure #FF00FF background and
empty gutters all around every figure. No magenta in the figure. Arrange exactly four equal columns and
five equal rows, twenty cells. Leave at least eight source pixels clear on each side at 1K. Use one
costume and face throughout. The top three rows are centred head and shoulder portraits. Keep eyes, jaw,
lip centre, hair and shoulders registered. Leave flat skin around the mouth. Row one from left to right
is neutral closed lips, blink, open A, wide I. Row two is small rounded U, smiling open E, round O,
closed N. Row three is happy, surprised, head tilted left, head tilted right. Rows four and five show
the same compact chibi dancer from crown to soles, feet on one common line, no stray pixels below. Leave
both shoes visible. Keep even the widest silhouette narrower than its height and fit every fingertip and
hair tip inside its own cell. Row four is four distinct beats of a gentle sway, centre, left, centre
with bent knees, right. Row five is sing with left hand out, sing with right hand out, arms raised in
celebration, then a polite lower bow. Follow this new reference exactly for her face, hairstyle,
proportions and headset. Place the mic well to the side of her cheek. Avoid tiny noise, stray pixels and
disconnected decorations. Give her a closed cobalt and cream varsity jacket, straight dark joggers and
coral high-top trainers with a white sole stripe. Use one broad diagonal stripe per sleeve. Curve both
tails downward inside the elbow span. Use a compact stepping dance with alternating planted feet and a
clear gap between the shoes. Keep the head size constant through the sway. Use a separate dark outline
for each foot. Bold dark eye outlines, clear white catchlights. Keep mic outside the cheek. Big happy
closed crescent eyes for happy portrait, tiny pupils for surprised. Tiny centered lip mark on flat peach
skin. Both hands always simple matching rounded gloves. Compact 2.5 heads tall. Alternate dramatic left
and right sways. Make last bow shorter than all other poses. No handheld microphones. No props. Preserve
curved forelock above bangs and white hair ribbons. Draw the two tails narrow and close to her body
falling vertically beside the elbows.

</details>

<details>
<summary>SIGNAL SUIT</summary>

Draw one 1K, 4:5 portrait sprite sheet for an unofficial, free, non-commercial Hatsune Miku fan project.
Match the same kind, youthful face, turquoise eyes, dark navy pixel outline, swept fringe, high
turquoise twin tails with pink tips and small headset in the reference. She is sixteen. Wholesome, fully
clothed, opaque layers, high neckline, torso covered to the waist and beyond, comfortable stage clothes
and closed shoes in every pose. No swimwear, revealing cuts, suggestive gestures or camera angles.
Straight-on eye-level view. Use clean square pixel clusters, flat colours, two tones per material, at
most fifteen visible colours in each of the portrait and body sets. No gradients, antialiasing, cast
shadows, glow, scenery, lettering, logos, numbers or grid lines. Use a solid pure #FF00FF background and
empty gutters all around every figure. No magenta in the figure. Arrange exactly four equal columns and
five equal rows, twenty cells. Leave at least eight source pixels clear on each side at 1K. Use one
costume and face throughout. The top three rows are centred head and shoulder portraits. Keep eyes, jaw,
lip centre, hair and shoulders registered. Leave flat skin around the mouth. Row one from left to right
is neutral closed lips, blink, open A, wide I. Row two is small rounded U, smiling open E, round O,
closed N. Row three is happy, surprised, head tilted left, head tilted right. Rows four and five show
the same compact chibi dancer from crown to soles, feet on one common line, no stray pixels below. Leave
both shoes visible. Keep even the widest silhouette narrower than its height and fit every fingertip and
hair tip inside its own cell. Row four is four distinct beats of a gentle sway, centre, left, centre
with bent knees, right. Row five is sing with left hand out, sing with right hand out, arms raised in
celebration, then a polite lower bow. Follow this new reference exactly for her face, hairstyle,
proportions and headset. Place the mic well to the side of her cheek. Avoid tiny noise, stray pixels and
disconnected decorations. Her costume throughout this sheet is a deep teal flightsuit with orange
shoulder stripes, cream collar below the chin, navy gloves and orange boots. Keep the twin tails curving
down close to the legs. No props. Bold dark eye outlines, clear white catchlights. Keep mic outside the
cheek. Big happy closed crescent eyes for happy portrait, tiny pupils for surprised. Tiny centered lip
mark on flat peach skin. Both hands always simple matching rounded gloves. Compact 2.5 heads tall.
Alternate dramatic left and right sways. Make last bow shorter than all other poses. No handheld
microphones. No props. Preserve curved forelock above bangs and white hair ribbons. Draw the two tails
narrow and close to her body falling vertically beside the elbows. Complete costume change. Deep teal
flight jacket with broad orange shoulder stripes and round astronaut patch, no keyboard collar. Orange
boots. Dark navy mittens on both hands in all body poses.

</details>

<details>
<summary>SUMMER BEAT</summary>

Draw one 1K, 4:5 portrait sprite sheet for an unofficial, free, non-commercial Hatsune Miku fan project.
Match the same kind, youthful face, turquoise eyes, dark navy pixel outline, swept fringe, high
turquoise twin tails with pink tips and small headset in the reference. She is sixteen. Wholesome, fully
clothed, opaque layers, high neckline, torso covered to the waist and beyond, comfortable stage clothes
and closed shoes in every pose. No swimwear, revealing cuts, suggestive gestures or camera angles.
Straight-on eye-level view. Use clean square pixel clusters, flat colours, two tones per material, at
most fifteen visible colours in each of the portrait and body sets. No gradients, antialiasing, cast
shadows, glow, scenery, lettering, logos, numbers or grid lines. Use a solid pure #FF00FF background and
empty gutters all around every figure. No magenta in the figure. Arrange exactly four equal columns and
five equal rows, twenty cells. Leave at least eight source pixels clear on each side at 1K. Use one
costume and face throughout. The top three rows are centred head and shoulder portraits. Keep eyes, jaw,
lip centre, hair and shoulders registered. Leave flat skin around the mouth. Row one from left to right
is neutral closed lips, blink, open A, wide I. Row two is small rounded U, smiling open E, round O,
closed N. Row three is happy, surprised, head tilted left, head tilted right. Rows four and five show
the same compact chibi dancer from crown to soles, feet on one common line, no stray pixels below. Leave
both shoes visible. Keep even the widest silhouette narrower than its height and fit every fingertip and
hair tip inside its own cell. Row four is four distinct beats of a gentle sway, centre, left, centre
with bent knees, right. Row five is sing with left hand out, sing with right hand out, arms raised in
celebration, then a polite lower bow. Follow this new reference exactly for her face, hairstyle,
proportions and headset. Place the mic well to the side of her cheek. Avoid tiny noise, stray pixels and
disconnected decorations. Give her a sunny yellow bucket sun hat with two hair openings, a loose high-
neck white T-shirt with teal sleeves reaching her elbows, a small sunflower patch, opaque navy knee-
length walking shorts, white socks and yellow trainers. Keep the shirt over the waistband even with
raised arms. Keep the brim above her eyes and show the yellow hat and teal sleeve edges in every
portrait. A cheerful outdoor music rehearsal. Bold dark eye outlines, clear white catchlights. Keep mic
outside the cheek. Big happy closed crescent eyes for happy portrait, tiny pupils for surprised. Tiny
centered lip mark on flat peach skin. Both hands always simple matching rounded gloves. Compact 2.5
heads tall. Alternate dramatic left and right sways. Make last bow shorter than all other poses.

</details>

<details>
<summary>SNOW GLOW</summary>

Draw one 1K, 4:5 portrait sprite sheet for an unofficial, free, non-commercial Hatsune Miku fan project.
Match the same kind, youthful face, turquoise eyes, dark navy pixel outline, swept fringe, high
turquoise twin tails with pink tips and small headset in the reference. She is sixteen. Wholesome, fully
clothed, opaque layers, high neckline, torso covered to the waist and beyond, comfortable stage clothes
and closed shoes in every pose. No swimwear, revealing cuts, suggestive gestures or camera angles.
Straight-on eye-level view. Use clean square pixel clusters, flat colours, two tones per material, at
most fifteen visible colours in each of the portrait and body sets. No gradients, antialiasing, cast
shadows, glow, scenery, lettering, logos, numbers or grid lines. Use a solid pure #FF00FF background and
empty gutters all around every figure. No magenta in the figure. Arrange exactly four equal columns and
five equal rows, twenty cells. Leave at least eight source pixels clear on each side at 1K. Use one
costume and face throughout. The top three rows are centred head and shoulder portraits. Keep eyes, jaw,
lip centre, hair and shoulders registered. Leave flat skin around the mouth. Row one from left to right
is neutral closed lips, blink, open A, wide I. Row two is small rounded U, smiling open E, round O,
closed N. Row three is happy, surprised, head tilted left, head tilted right. Rows four and five show
the same compact chibi dancer from crown to soles, feet on one common line, no stray pixels below. Leave
both shoes visible. Keep even the widest silhouette narrower than its height and fit every fingertip and
hair tip inside its own cell. Row four is four distinct beats of a gentle sway, centre, left, centre
with bent knees, right. Row five is sing with left hand out, sing with right hand out, arms raised in
celebration, then a polite lower bow. Follow this new reference exactly for her face, hairstyle,
proportions and headset. Place the mic well to the side of her cheek. Avoid tiny noise, stray pixels and
disconnected decorations. Give her an ice-blue hooded winter coat, navy trousers, mittens, white boots
with navy soles and a teal scarf below the chin. Frame warm peach cheeks with a deep navy inner hood.
Use bold dark upper eyelids, two distinct turquoise irises and one clean white catchlight per open eye,
even in the little dancing poses. Keep both eyes open on the standing beats. Show the blink only in its
own portrait. No snow particles. Bold dark eye outlines, clear white catchlights. Keep mic outside the
cheek. Big happy closed crescent eyes for happy portrait, tiny pupils for surprised. Tiny centered lip
mark on flat peach skin. Both hands always simple matching rounded gloves. Compact 2.5 heads tall.
Alternate dramatic left and right sways. Make last bow shorter than all other poses. No handheld
microphones. No props. Preserve curved forelock above bangs and white hair ribbons. Draw the two tails
narrow and close to her body falling vertically beside the elbows. Distinct winter costume, cream
earmuffs and fluffy white fur trimmed hood down on shoulders in every drawing. Deep blue mittens in
every pose. Tall narrow pose with flowing tails tucked behind elbows. Keep the forelock. Make both eyes
BIG with bright highlights and bold lash lines.

</details>

<details>
<summary>FESTIVAL</summary>

Draw one 1K, 4:5 portrait sprite sheet for an unofficial, free, non-commercial Hatsune Miku fan project.
Match the same kind, youthful face, turquoise eyes, dark navy pixel outline, swept fringe, high
turquoise twin tails with pink tips and small headset in the reference. She is sixteen. Wholesome, fully
clothed, opaque layers, high neckline, torso covered to the waist and beyond, comfortable stage clothes
and closed shoes in every pose. No swimwear, revealing cuts, suggestive gestures or camera angles.
Straight-on eye-level view. Use clean square pixel clusters, flat colours, two tones per material, at
most fifteen visible colours in each of the portrait and body sets. No gradients, antialiasing, cast
shadows, glow, scenery, lettering, logos, numbers or grid lines. Use a solid pure #FF00FF background and
empty gutters all around every figure. No magenta in the figure. Arrange exactly four equal columns and
five equal rows, twenty cells. Leave at least eight source pixels clear on each side at 1K. Use one
costume and face throughout. The top three rows are centred head and shoulder portraits. Keep eyes, jaw,
lip centre, hair and shoulders registered. Leave flat skin around the mouth. Row one from left to right
is neutral closed lips, blink, open A, wide I. Row two is small rounded U, smiling open E, round O,
closed N. Row three is happy, surprised, head tilted left, head tilted right. Rows four and five show
the same compact chibi dancer from crown to soles, feet on one common line, no stray pixels below. Leave
both shoes visible. Keep even the widest silhouette narrower than its height and fit every fingertip and
hair tip inside its own cell. Row four is four distinct beats of a gentle sway, centre, left, centre
with bent knees, right. Row five is sing with left hand out, sing with right hand out, arms raised in
celebration, then a polite lower bow. Follow this new reference exactly for her face, hairstyle,
proportions and headset. Place the mic well to the side of her cheek. Avoid tiny noise, stray pixels and
disconnected decorations. Give her a deep indigo festival coat with coral trim, fitted cuffs, a high
cream underlayer, a wide tied sash, full-length indigo trousers and white festival sneakers. A small red
flower clips into the headset. Fold sleeves inward and bring twin tails down beside her legs so the
figure fills the cell vertically. Keep hands apart from the sash and the two shoe soles crisp. Nothing
hanging or floating below them. Bold dark eye outlines, clear white catchlights. Keep mic outside the
cheek. Big happy closed crescent eyes for happy portrait, tiny pupils for surprised. Tiny centered lip
mark on flat peach skin. Both hands always simple matching rounded gloves. Compact 2.5 heads tall.
Alternate dramatic left and right sways. Make last bow shorter than all other poses. No handheld
microphones. No props. Preserve curved forelock above bangs and white hair ribbons. Draw the two tails
narrow and close to her body falling vertically beside the elbows. Change costume everywhere. Indigo
kimono jacket, opaque white collar, cropped sleeves over white long undersleeves. Red flower hair
ornament, gold obi sash, red gloves on both hands. Show no microphone except the headset. Equal sized
rows with magenta gutters. Keep forelock.

</details>

<details>
<summary>MOON CIRCUIT</summary>

Draw one 1K, 4:5 portrait sprite sheet for an unofficial, free, non-commercial Hatsune Miku fan project.
Match the same kind, youthful face, turquoise eyes, dark navy pixel outline, swept fringe, high
turquoise twin tails with pink tips and small headset in the reference. She is sixteen. Wholesome, fully
clothed, opaque layers, high neckline, torso covered to the waist and beyond, comfortable stage clothes
and closed shoes in every pose. No swimwear, revealing cuts, suggestive gestures or camera angles.
Straight-on eye-level view. Use clean square pixel clusters, flat colours, two tones per material, at
most fifteen visible colours in each of the portrait and body sets. No gradients, antialiasing, cast
shadows, glow, scenery, lettering, logos, numbers or grid lines. Use a solid pure #FF00FF background and
empty gutters all around every figure. No magenta in the figure. Arrange exactly four equal columns and
five equal rows, twenty cells. Leave at least eight source pixels clear on each side at 1K. Use one
costume and face throughout. The top three rows are centred head and shoulder portraits. Keep eyes, jaw,
lip centre, hair and shoulders registered. Leave flat skin around the mouth. Row one from left to right
is neutral closed lips, blink, open A, wide I. Row two is small rounded U, smiling open E, round O,
closed N. Row three is happy, surprised, head tilted left, head tilted right. Rows four and five show
the same compact chibi dancer from crown to soles, feet on one common line, no stray pixels below. Leave
both shoes visible. Keep even the widest silhouette narrower than its height and fit every fingertip and
hair tip inside its own cell. Row four is four distinct beats of a gentle sway, centre, left, centre
with bent knees, right. Row five is sing with left hand out, sing with right hand out, arms raised in
celebration, then a polite lower bow. Follow this new reference exactly for her face, hairstyle,
proportions and headset. Place the mic well to the side of her cheek. Avoid tiny noise, stray pixels and
disconnected decorations. Her costume throughout this sheet is a midnight pointed witch hat with a gold
crescent, plum capelet, indigo high-neck tunic with gold trim, long navy trousers, violet boots. Keep
the twin tails curving down close to the legs. No props. Bold dark eye outlines, clear white
catchlights. Keep mic outside the cheek. Big happy closed crescent eyes for happy portrait, tiny pupils
for surprised. Tiny centered lip mark on flat peach skin. Both hands always simple matching rounded
gloves. Compact 2.5 heads tall. Alternate dramatic left and right sways. Make last bow shorter than all
other poses. No handheld microphones. No props. Preserve curved forelock above bangs and white hair
ribbons. Draw the two tails narrow and close to her body falling vertically beside the elbows. CHANGE
COSTUME in every portrait and dance sprite. Matching small pointed witch hat with gold crescent, plum
tunic and cape with a large gold clasp. No keyboard collar.

</details>

<details>
<summary>Banner</summary>

Unofficial free non-commercial Hatsune Miku fan art. She is sixteen. Wholesome, fully clothed, opaque
layers, high neckline, torso completely covered even when arms are raised, full-length opaque leggings
and closed shoes. No swimwear, revealing cuts, suggestive gestures or camera angles. Straight-on eye-
level view. No writing, logos or labels. Follow this new reference exactly for her face, hairstyle,
proportions and headset. Place the mic well to the side of her cheek. Avoid tiny noise, stray pixels and
disconnected decorations. A long tailored white concert tunic with navy side panels, a thin coral-pink
seam and a little piano-key motif on the high collar, long fitted navy sleeves with white cuffs, opaque
dark navy leggings, white and teal ankle boots. Very wide landscape hero illustration, polished cel-
shaded anime art. Keep the entire LEFT 42 percent plain dark midnight navy for the site copy. Place her
smiling face at the right third, in a lively waist-up singing pose, both pink-tipped tails curling, a
curved piano keyboard along the lower right, turquoise and coral equalizer bars and a fine waveform
behind her on the right. No text. Leave generous vertical padding for a panoramic crop.

</details>

<details>
<summary>Icon</summary>

Unofficial free non-commercial Hatsune Miku fan art. She is sixteen. Wholesome, fully clothed, opaque
layers, high neckline, torso completely covered even when arms are raised, full-length opaque leggings
and closed shoes. No swimwear, revealing cuts, suggestive gestures or camera angles. Straight-on eye-
level view. No writing, logos or labels. Follow this new reference exactly for her face, hairstyle,
proportions and headset. Place the mic well to the side of her cheek. Avoid tiny noise, stray pixels and
disconnected decorations. A long tailored white concert tunic with navy side panels, a thin coral-pink
seam and a little piano-key motif on the high collar, long fitted navy sleeves with white cuffs, opaque
dark navy leggings, white and teal ankle boots. One striking square app icon. Oversized centred singing
face and headset against flat midnight navy, tightly framed by turquoise twin tails with pink tips at
lower corners. One short row of bold ivory and navy piano keys along the bottom edge. Clear silhouette,
big sparkling eyes, high-contrast cel shading legible at 32 pixels. Full bleed square.

</details>
