---
name: coloring-page
description: Use when the user types a short scene, place or theme (Thai or English, for example "ร้านกาแฟ", "คริสต์มาส", "ห้องสมุด, ทะเล") and wants a coloring page prompt in their saved style, which they call extreme maximalist, hidden objects, almost no empty spaces (cute kawaii black-and-white line art).
---

# Coloring Page: Extreme Maximalist / Hidden Objects / Almost No Empty Spaces

## Overview

The user's saved style DNA for coloring pages, reverse-engineered from their "Plan a better you" page
(girl with headphones at a cozy desk, cat asleep on books). The user types only a scene; this skill
supplies everything else and returns one paste-ready English prompt for ChatGPT image generation (or any
image model).

**Core principle:** the STYLE DNA and AVOID blocks never change, so every page in a series looks like the
same book. Only the SCENE block changes.

## Input

- **Required:** a scene, place or theme, in any language.
- **Optional overrides**, used only when the user writes them: character (ผู้ชาย, เด็กผู้ชาย, หมี...),
  pet, sign text, difficulty (เด็ก / ง่าย, or ผู้ใหญ่ / ยาก).
- Several scenes separated by commas or new lines: one prompt per scene.
- Fill every slot with your own choices instead of asking the user questions.

## Output (exactly these parts, in this order, for each scene)

1. One Thai line: `ตัวละคร: … · สัตว์: … · ข้อความ: "…"`
2. One code block containing, in order: the STYLE DNA block (verbatim), a blank line, the filled SCENE
   block, a blank line, the difficulty line if one applies, the AVOID block (verbatim).

When the user wrote the sign text in Thai, add one more Thai line after the code block saying that image
models often misspell Thai letters, so check the text after generating.

## STYLE DNA block (copy verbatim)

```
Extreme maximalist hidden-object coloring page with almost no empty space. Black-and-white line art for teens and adults, portrait 3:4, enclosed in a thin rectangular black border.
Line style: cute kawaii cartoon, clean bold uniform black outlines, smooth rounded lines, every shape fully closed for coloring. Pure white fill everywhere: no shading, no gray, no gradients, no hatching, no color. Only the eye pupils are solid black, with small white highlights.
Composition: three layers. A detailed background across the top, the main character and a sleepy pet in the middle, and a crowded foreground of themed objects wrapping around the bottom edge. Objects overlap and fill every corner. Small decorative motifs (hearts, stars, five-petal flowers, tiny bears, bows) and tiny hidden items are tucked into every gap, like a seek-and-find page. Fabrics, containers and book covers use gingham, plaid and simple flower patterns. The character's face is the focal point. Medium detail: shapes large enough to color with colored pencils or markers.
Mood: cozy, calm, cheerful.
```

## SCENE block (fill every bracket)

```
Scene: [PLACE, with 2–3 concrete details].
Main character: a cheerful young girl with [HAIRSTYLE], big round sparkly eyes, a small smile and tiny blush lines, wearing [OUTFIT] decorated with [SIMPLE PATTERN], [ACTION THAT FITS THE SCENE], with her face in the upper half of the page.
Companion: [PET] [COZY ACTION: sleeping, curled up, peeking] on [OBJECT].
Background: [WINDOW VIEW OR WALL], with [5–7 DECOR ITEMS].
Foreground: crowded edge to edge with [10–14 SMALL THEMED OBJECTS], at least two with gingham or plaid patterns, and [PLANTS OR FLOWERS] in the bottom corners.
Hidden objects: tuck [5–6 TINY THEMED ITEMS] into gaps around the page.
Text: a [NOTE, SIGN, BANNER OR CHALKBOARD THAT FITS THE PLACE] reads "[SIGN TEXT]" in rounded hand-lettering with a small heart.
```

## Filling the slots

| Slot | What to put |
|---|---|
| Character | A young girl unless the user named another character; then rewrite the "Main character" sentence for that character and keep the eyes, smile and blush description. Change the hairstyle and outfit from scene to scene. |
| Pet | One animal that suits the scene, sleeping or curled up on a themed object. |
| Background, foreground, hidden objects | Concrete, nameable objects that belong to the scene (e.g. "a pour-over kettle", "a cake stand with strawberry cake"), each named once. |
| Sign text | The user's text verbatim when given. Otherwise English, 5 words or fewer, positive, tied to the scene. |
| Difficulty line | เด็ก / ง่าย: `Difficulty: simpler version for kids, fewer and larger shapes, thicker lines.` ผู้ใหญ่ / ยาก: `Difficulty: extra intricate, more pattern fills and more tiny hidden items.` No line when the user gave no difficulty. |

## AVOID block (copy verbatim)

```
Avoid: shading, grayscale, gradients, any color, cross-hatching, sketchy or rough lines, photorealism, large empty areas, tiny unreadable details, any text other than the sign, watermark, signature.
```

## Example

Input: `ร้านกาแฟ`

ตัวละคร: สาวผมมวยสองข้าง ใส่ผ้ากันเปื้อนลายเดซี่ · สัตว์: แมวขาวนอนบนกระสอบเมล็ดกาแฟ · ข้อความ: "But first, coffee"

```
Extreme maximalist hidden-object coloring page with almost no empty space. Black-and-white line art for teens and adults, portrait 3:4, enclosed in a thin rectangular black border.
Line style: cute kawaii cartoon, clean bold uniform black outlines, smooth rounded lines, every shape fully closed for coloring. Pure white fill everywhere: no shading, no gray, no gradients, no hatching, no color. Only the eye pupils are solid black, with small white highlights.
Composition: three layers. A detailed background across the top, the main character and a sleepy pet in the middle, and a crowded foreground of themed objects wrapping around the bottom edge. Objects overlap and fill every corner. Small decorative motifs (hearts, stars, five-petal flowers, tiny bears, bows) and tiny hidden items are tucked into every gap, like a seek-and-find page. Fabrics, containers and book covers use gingham, plaid and simple flower patterns. The character's face is the focal point. Medium detail: shapes large enough to color with colored pencils or markers.
Mood: cozy, calm, cheerful.

Scene: a tiny cozy coffee shop counter with a big arched window and a chalkboard menu.
Main character: a cheerful young girl with two hair buns and soft bangs, big round sparkly eyes, a small smile and tiny blush lines, wearing a barista apron decorated with little daisies over a striped shirt, pouring latte art into a cup, with her face in the upper half of the page.
Companion: a fluffy white cat curled up asleep on a sack of coffee beans.
Background: an arched window showing a street with awnings and lamp posts, with a shelf of jars and mugs, string lights, hanging plants, a wall clock, a chalkboard menu and a framed picture of a coffee cup.
Foreground: crowded edge to edge with an espresso machine, a pour-over kettle, a coffee grinder, stacked mugs with hearts, croissants, a cake stand with strawberry cake, a cookie jar, a milk pitcher, a bowl of sugar cubes, a tip jar, a menu card, a gingham napkin, a plaid tea towel, and potted ferns in the bottom corners.
Hidden objects: tuck tiny coffee beans, a teaspoon, a bear-shaped cookie, a heart-shaped donut, a paper star and a sleeping mouse into gaps around the page.
Text: a small chalkboard sign on the counter reads "But first, coffee" in rounded hand-lettering with a small heart.

Avoid: shading, grayscale, gradients, any color, cross-hatching, sketchy or rough lines, photorealism, large empty areas, tiny unreadable details, any text other than the sign, watermark, signature.
```

## Common mistakes

| Mistake | Effect | Fix |
|---|---|---|
| Rewording the STYLE DNA block | Line weight and density drift between pages, so the series stops looking like one book | Copy it verbatim every time |
| Vague objects ("cafe things") | The model leaves empty space | Name each object |
| Sign text longer than 5 words | Misspelled letters in the image | Keep it short |
