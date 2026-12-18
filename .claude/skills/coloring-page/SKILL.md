---
name: coloring-page
description: Use when the user types a short scene, place or theme (Thai or English, for example "ร้านกาแฟ", "คริสต์มาส ระดับ 4", "ห้องสมุด, ทะเล", "สวน ทุกระดับ") and wants a coloring page prompt in their saved style (cute kawaii black-and-white line art, from Cozy up to extreme maximalist hidden-object pages with almost no empty space).
---

# Coloring Page: Kawaii Line Art, Detail Levels 1–4

## Overview

The user's saved style DNA for coloring pages, reverse-engineered from their "Plan a better you" page
(girl with headphones at a cozy desk, cat asleep on books). The user types only a scene and, optionally,
a detail level; this skill supplies everything else and returns paste-ready English prompts for
ChatGPT image generation (or any image model). With no level given, the user gets two prompts for the
same scene: level 3 and level 4.

**Core principle:** BASE STYLE and AVOID never change, so every page looks like the same book. The
LEVEL block sets how dense the page is. Only the SCENE block changes from page to page.

## Detail levels

| Level | Name | What the user gets | Background decor | Foreground objects | Hidden items |
|---|---|---|---|---|---|
| 1 | Cozy | Decorations around the room, plain surfaces, white space | 3–4 | 5–7 | none |
| 2 | Detailed | Patterns on everything: fabrics, books, objects, plants | 4–5 | 7–9 | none |
| 3 | Maximalist | Almost no empty space, small items in every gap (the original "Plan a better you" page) | 5–7 | 10–14 | 5–6 |
| 4 | Extreme Detail | Packed edge to edge like a hidden-object puzzle, hours of coloring | 8–10 | 15–20 | 15–20 |

**Reading the level from the input:**

| The user writes | Level |
|---|---|
| Nothing about level | 3 and 4 (two prompts, see below) |
| `ระดับ N`, `เลเวล N`, `lv N`, `level N`, or a lone digit 1–4 after the scene | N |
| `cozy` · `detailed` · `maximalist` · `extreme` | 1 · 2 · 3 · 4 |
| `เด็ก`, `ง่าย` | 1 |
| `ยาก`, `ละเอียดสุด` | 4 |
| `ทุกระดับ`, `all levels` | 1, 2, 3 and 4 (see below) |

## Input

- **Required:** a scene, place or theme, in any language.
- **Optional:** a level (table above), and overrides the user writes explicitly: character (ผู้ชาย,
  เด็กผู้ชาย, หมี...), pet, sign text.
- Several scenes separated by commas or new lines: one prompt per scene.
- Fill every slot with your own choices instead of asking the user questions.

## Output (exactly these parts, in this order, for each prompt)

1. One Thai line: `ระดับ: N ชื่อระดับ · ตัวละคร: … · สัตว์: … · ข้อความ: "…"`
2. One code block containing, in order, separated by blank lines: BASE STYLE (verbatim), the chosen
   LEVEL block (verbatim), the filled SCENE block, AVOID (verbatim).

When the user wrote the sign text in Thai, add one more Thai line after the code block saying that image
models often misspell Thai letters, so check the text after generating.

**When one scene gets several levels** (no level given → levels 3 and 4; `ทุกระดับ` → levels 1 to 4):
choose the scene once at the highest level (character, pet, sign, and full item lists at that level's
counts), then for each lower level keep the same character, pet and sign and use the first N items of
each list, per the level table. Output the prompts from the lowest level to the highest. This way the
pages differ only in density.

## BASE STYLE (copy verbatim)

```
Black-and-white coloring page for teens and adults, portrait 3:4, enclosed in a thin rectangular black border.
Line style: cute kawaii cartoon, clean bold uniform black outlines, smooth rounded lines, every shape fully closed for coloring. Pure white fill everywhere: no shading, no gray, no gradients, no hatching, no color. Only the eye pupils are solid black, with small white highlights.
Composition: three layers. A background across the top, the main character and a sleepy pet in the middle, and a foreground of themed objects along the bottom edge. The character's face is the focal point.
Mood: cozy, calm, cheerful.
```

## LEVEL blocks (copy exactly one, verbatim)

Level 1 – Cozy:
```
Detail level 1 of 4 – Cozy: decorate the room around the character with a few cozy items (wall decor, a shelf, plants, a window view). Most surfaces are plain, with only one or two simple patterns. Leave comfortable white space between objects. Large, easy shapes that can be colored in under an hour.
```

Level 2 – Detailed:
```
Detail level 2 of 4 – Detailed: a cozy, decorated room with patterns on nearly everything: gingham, plaid, polka dots, stripes and little flowers on fabrics, clothing, book covers, mugs and containers, and veins on every leaf. Some white space remains between groups of objects. Medium-size shapes.
```

Level 3 – Maximalist:
```
Detail level 3 of 4 – Maximalist: a richly decorated room with patterns on nearly everything (gingham, plaid, polka dots, stripes, little flowers, leaf veins) and almost no empty space. Objects overlap and fill every corner, and small motifs (hearts, stars, five-petal flowers, tiny bears, bows) and tiny items are tucked into every gap. Shapes stay large enough to color with colored pencils or markers.
```

Level 4 – Extreme Detail:
```
Detail level 4 of 4 – Extreme Detail, hidden-object style: a richly decorated room with patterns on everything, packed edge to edge with layers of objects behind objects, patterns inside patterns, and no empty space at all. Many small hidden items (tiny animals, keys, stars, hearts, mushrooms, butterflies) are tucked into the scene for the colorist to search for, like a hidden-object puzzle. Many small but fully closed shapes, enough to keep someone coloring for hours.
```

## SCENE block (fill every bracket; counts come from the level table)

```
Scene: [PLACE, with 2–3 concrete details].
Main character: a cheerful young girl with [HAIRSTYLE], big round sparkly eyes, a small smile and tiny blush lines, wearing [OUTFIT] decorated with [SIMPLE PATTERN], [ACTION THAT FITS THE SCENE], with her face in the upper half of the page.
Companion: [PET] [COZY ACTION: sleeping, curled up, peeking] on [OBJECT].
Background: [WINDOW VIEW OR WALL], with [BACKGROUND DECOR ITEMS].
Foreground: [FOREGROUND OBJECTS], with [PLANTS OR FLOWERS] in the bottom corners.
Hidden objects: tuck [HIDDEN ITEMS] into gaps around the page.
Text: a [NOTE, SIGN, BANNER OR CHALKBOARD THAT FITS THE PLACE] reads "[SIGN TEXT]" in rounded hand-lettering with a small heart.
```

At levels 1 and 2 the SCENE block has no `Hidden objects:` line.

## Filling the slots

| Slot | What to put |
|---|---|
| Character | A young girl unless the user named another character; then rewrite the "Main character" sentence for that character and keep the eyes, smile and blush description. Change the hairstyle and outfit from scene to scene. |
| Pet | One animal that suits the scene, sleeping or curled up on a themed object. |
| Decor, foreground, hidden items | Concrete, nameable objects that belong to the scene (e.g. "a pour-over kettle", "a cake stand with strawberry cake"), each named once, in the counts the level table gives. |
| Sign text | The user's text verbatim when given. Otherwise English, 5 words or fewer, positive, tied to the scene. |

## AVOID (copy verbatim)

```
Avoid: shading, grayscale, gradients, any color, cross-hatching, sketchy or rough lines, photorealism, shapes too tiny to color, any text other than the sign, watermark, signature.
```

## Example

Input: `ร้านกาแฟ ระดับ 3`

ระดับ: 3 Maximalist · ตัวละคร: สาวผมมวยสองข้าง ใส่ผ้ากันเปื้อนลายเดซี่ · สัตว์: แมวขาวนอนบนกระสอบเมล็ดกาแฟ · ข้อความ: "But first, coffee"

```
Black-and-white coloring page for teens and adults, portrait 3:4, enclosed in a thin rectangular black border.
Line style: cute kawaii cartoon, clean bold uniform black outlines, smooth rounded lines, every shape fully closed for coloring. Pure white fill everywhere: no shading, no gray, no gradients, no hatching, no color. Only the eye pupils are solid black, with small white highlights.
Composition: three layers. A background across the top, the main character and a sleepy pet in the middle, and a foreground of themed objects along the bottom edge. The character's face is the focal point.
Mood: cozy, calm, cheerful.

Detail level 3 of 4 – Maximalist: a richly decorated room with patterns on nearly everything (gingham, plaid, polka dots, stripes, little flowers, leaf veins) and almost no empty space. Objects overlap and fill every corner, and small motifs (hearts, stars, five-petal flowers, tiny bears, bows) and tiny items are tucked into every gap. Shapes stay large enough to color with colored pencils or markers.

Scene: a tiny cozy coffee shop counter with a big arched window and a chalkboard menu.
Main character: a cheerful young girl with two hair buns and soft bangs, big round sparkly eyes, a small smile and tiny blush lines, wearing a barista apron decorated with little daisies over a striped shirt, pouring latte art into a cup, with her face in the upper half of the page.
Companion: a fluffy white cat curled up asleep on a sack of coffee beans.
Background: an arched window showing a street with awnings and lamp posts, with a shelf of jars and mugs, string lights, hanging plants, a wall clock, a chalkboard menu and a framed picture of a coffee cup.
Foreground: an espresso machine, a pour-over kettle, a coffee grinder, stacked mugs with hearts, croissants, a cake stand with strawberry cake, a cookie jar, a milk pitcher, a bowl of sugar cubes, a tip jar, a menu card, a gingham napkin, a plaid tea towel, with potted ferns in the bottom corners.
Hidden objects: tuck tiny coffee beans, a teaspoon, a bear-shaped cookie, a heart-shaped donut, a paper star and a sleeping mouse into gaps around the page.
Text: a small chalkboard sign on the counter reads "But first, coffee" in rounded hand-lettering with a small heart.

Avoid: shading, grayscale, gradients, any color, cross-hatching, sketchy or rough lines, photorealism, shapes too tiny to color, any text other than the sign, watermark, signature.
```

## Common mistakes

| Mistake | Effect | Fix |
|---|---|---|
| Rewording BASE STYLE or a LEVEL block | Pages in a series stop looking like one book | Copy them verbatim every time |
| Item counts that do not match the level | Level 1 looks crowded, or level 4 looks sparse | Use the counts in the level table |
| Vague objects ("cafe things") | The model leaves empty space | Name each object |
| Sign text longer than 5 words | Misspelled letters in the image | Keep it short |
