---
name: coloring-page
description: Use when the user types a short scene, place or theme (Thai or English, for example "ร้านกาแฟ", "คริสต์มาส ระดับ 4", "ลอนดอน ไม่มีคน", "ยีราฟ ปาร์ตี้ชา", "ห้องสมุด, ทะเล", "สวน ทุกระดับ") and wants a coloring page prompt in their saved style (cute kawaii black-and-white line art: four scene types, detail levels from Cozy up to extreme maximalist hidden-object pages with almost no empty space).
---

# Coloring Page: Kawaii Line Art, 4 Scene Types × 4 Detail Levels

## Overview

The user's saved style DNA for coloring pages, reverse-engineered from their "Plan a better you" page
and 11 more pages in the same family. The user types only a scene and, optionally, a scene type and a
detail level; this skill supplies everything else and returns paste-ready English prompts for ChatGPT
image generation (or any image model). With no level given, the user gets two prompts for the same
scene: level 3 and level 4.

**Core principle:** BASE STYLE and AVOID never change, so every page looks like the same book. The TYPE
block sets the layout, the LEVEL block sets how dense the page is, and only the SCENE block changes from
page to page.

## Scene types

| Key | Type | What it is |
|---|---|---|
| `ROOM` | Room, one character (default) | An indoor place (cafe, library, bedroom, kitchen). The face of the girl is the focal point. |
| `GROUP` | Room, group of three | An indoor place with three girls doing different things (drinking, reading, working, drawing, sleeping). |
| `STREET` | Shop front or street | The outside of a shop, a street, a market, a city corner. Hero is a small animal, snowman or plush (a walking girl when people are asked for). |
| `ANIMALS` | Animals as the characters | Three to six animals of one species acting like people (tea party, picnic, birthday). |

**Reading the type from the input:**

| The user writes | Type |
|---|---|
| Nothing about type, and the place is indoors | `ROOM` |
| `หลายคน`, `เพื่อน`, `3 คน`, `group` | `GROUP` |
| `ไม่มีคน`, `หน้าร้าน`, `ถนน`, `ข้างนอก`, `outdoor`, `street`, or a place that is outdoors by nature (street, market, city, garden, beach) | `STREET` |
| `มีคน` together with a `STREET` scene | `STREET` with a young girl as the hero |
| `สัตว์`, or an animal named as the main characters (e.g. `ยีราฟ ปาร์ตี้ชา`) | `ANIMALS` |
| `จัตุรัส`, `square` | keeps the type, and in BASE STYLE `portrait 3:4` becomes `portrait 8:9` |

## Detail levels

| Level | Name | What the user gets | Background decor | Foreground objects | Hidden items | Signs |
|---|---|---|---|---|---|---|
| 1 | Cozy | Decorations around the scene, plain surfaces, white space | 3–4 | 5–7 | none | 1 |
| 2 | Detailed | Patterns on everything: fabrics, books, objects, plants | 4–5 | 7–9 | none | 1 |
| 3 | Maximalist | Almost no empty space, small items in every gap (the original "Plan a better you" page) | 5–7 | 10–14 | 5–6 | 1–2 |
| 4 | Extreme Detail | Packed edge to edge like a hidden-object puzzle, hours of coloring | 8–10 | 15–20 | 15–20 | 2–4 |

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
- **Optional:** a scene type and a level (tables above), and overrides the user writes explicitly:
  character (ผู้ชาย, เด็กผู้ชาย, หมี...), pet, sign text.
- Several scenes separated by commas or new lines: one set of prompts per scene.
- Fill every slot with your own choices instead of asking the user questions.

## Output (exactly these parts, in this order, for each prompt)

1. One Thai line: `ประเภท: … · ระดับ: N ชื่อระดับ · ตัวละคร: … · สัตว์: … · ข้อความ: "…"`
2. One code block containing, in order, separated by blank lines: BASE STYLE (verbatim), the chosen
   TYPE block (verbatim), the chosen LEVEL block (verbatim), the filled SCENE block, AVOID (verbatim).

When the user wrote the sign text in Thai, add one more Thai line after the code block saying that image
models often misspell Thai letters, so check the text after generating.

**When one scene gets several levels** (no level given → levels 3 and 4; `ทุกระดับ` → levels 1 to 4):
choose the scene once at the highest level (characters, pet, signs, and full item lists at that level's
counts), then for each lower level keep the same characters, pet and first sign and use the first N items
of each list, per the level table. Output the prompts from the lowest level to the highest. This way the
pages differ only in density.

## BASE STYLE (copy verbatim)

```
Black-and-white coloring page for teens and adults, portrait 3:4, enclosed in a thin rectangular black border.
Line style: cute kawaii cartoon, clean bold uniform black outlines, smooth rounded lines, every shape fully closed for coloring. Pure white fill everywhere: no shading, no gray, no gradients, no hatching, no color. Only the eye pupils and any chalkboard sign are solid black (chalkboard lettering stays white), with small white highlights in the eyes.
Mood: cozy, calm, cheerful.
```

## TYPE blocks (copy exactly one, verbatim)

ROOM – Room, one character (default):
```
Composition: three layers. A background across the top, the main character and a sleepy pet in the middle, and a foreground of themed objects along the bottom edge. The character's face is the focal point.
```

GROUP – Room, group of three:
```
Composition: an interior with three cheerful characters at separate tables or corners, each doing a different activity, and a sleepy pet in the foreground. The front character is the largest, with her face clearly visible as the focal point. A themed background across the top and a foreground of themed objects along the bottom edge.
```

STREET – Shop front or street:
```
Composition: an exterior view of a shop front or street. A large themed sign, a striped awning, a window full of items and a doorway, with buildings, lamp posts and landmarks behind. The hero stands at the front as the focal point, with small animals peeking from windows and corners. A foreground of themed objects, planters and flowers along the bottom edge.
```

ANIMALS – Animals as the characters:
```
Composition: a group of cute animals of one species acting like people around a central table in a garden or room. Each has a different accessory. One animal at the front is the focal point. A background of leaves, flowers and a small shop or tree, and a foreground of gifts, baskets and flowers along the bottom edge.
```

## LEVEL blocks (copy exactly one, verbatim)

Level 1 – Cozy:
```
Detail level 1 of 4 – Cozy: decorate the scene around the characters with a few cozy items (plants, lanterns, signs, flowers, wall decor). Most surfaces are plain, with only one or two simple patterns. Leave comfortable white space between objects. Large, easy shapes that can be colored in under an hour.
```

Level 2 – Detailed:
```
Detail level 2 of 4 – Detailed: a cozy, decorated scene with patterns on nearly everything: gingham, plaid, polka dots, stripes and little flowers on fabrics, clothing, book covers, mugs and containers, and veins on every leaf. Some white space remains between groups of objects. Medium-size shapes.
```

Level 3 – Maximalist:
```
Detail level 3 of 4 – Maximalist: a richly decorated scene with patterns on nearly everything (gingham, plaid, polka dots, stripes, little flowers, leaf veins) and almost no empty space. Objects overlap and fill every corner, and small motifs (hearts, stars, five-petal flowers, tiny bears, bows) and tiny items are tucked into every gap. Shapes stay large enough to color with colored pencils or markers.
```

Level 4 – Extreme Detail:
```
Detail level 4 of 4 – Extreme Detail, hidden-object style: a richly decorated scene with patterns on everything, packed edge to edge with layers of objects behind objects, patterns inside patterns, and no empty space at all. Many small hidden items (tiny animals, keys, stars, hearts, mushrooms, butterflies) are tucked into the scene for the colorist to search for, like a hidden-object puzzle. Many small but fully closed shapes, enough to keep someone coloring for hours.
```

## SCENE block (fill every bracket; counts come from the level table)

```
Scene: [PLACE, with 2–3 concrete details].
Characters: [CHARACTERS for the scene type].
Companion: [PET] [sleeping, curled up or peeking] on [OBJECT].
Background: [WINDOW VIEW, WALL OR BUILDINGS], with [BACKGROUND DECOR ITEMS].
Foreground: [FOREGROUND OBJECTS], with [PLANTS OR FLOWERS] in the bottom corners.
Hidden objects: tuck [HIDDEN ITEMS] into gaps around the page.
Text: [A SIGN, NOTE OR CHALKBOARD THAT FITS THE PLACE] reads "[SIGN TEXT]" in rounded hand-lettering with a small heart[; one more sentence per extra sign].
```

At levels 1 and 2 the SCENE block has no `Hidden objects:` line.

The `Characters:` slot by type:

| Type | Characters |
|---|---|
| `ROOM` | a cheerful young girl with [HAIRSTYLE], big round sparkly eyes, a small smile and tiny blush lines, wearing [OUTFIT] decorated with [SIMPLE PATTERN], [ACTION THAT FITS THE SCENE], with her face in the upper half of the page |
| `GROUP` | three cheerful girls with different hairstyles, each with big round sparkly eyes, a small smile and tiny blush lines, in cozy outfits with simple patterns: [GIRL 1 + ACTION]; [GIRL 2 + ACTION]; and the largest girl in front, [GIRL 3 + ACTION] |
| `STREET` | [HERO: a cute small animal, snowman or plush in a plaid scarf; a young girl walking only if the user asked for people] [ACTION], with big round sparkly eyes and a small smile |
| `ANIMALS` | [4–6] cute [ANIMAL]s with [PATTERN, e.g. polka dots], big round sparkly eyes and small smiles, each with a different accessory ([glasses, scarf, bow, crown, flower wreath]), [GROUP ACTION] |

`Companion:` for `ANIMALS` is a small bird or ladybug perched nearby; for `STREET` it is a small animal
that suits the scene.

## Filling the slots

| Slot | What to put |
|---|---|
| Characters | Use the row for the scene type. Change hairstyle, outfit and accessories from scene to scene. When the user names another character (ผู้ชาย, เด็กผู้ชาย, หมี...), rewrite the sentence for that character and keep the eyes, smile and blush description. |
| Pet | One animal that suits the scene, sleeping or curled up on a themed object. |
| Decor, foreground, hidden items | Concrete, nameable objects that belong to the scene (e.g. "a pour-over kettle", "a cake stand with strawberry cake"), each named once, in the counts the level table gives. |
| Signs | The user's text verbatim when given. Otherwise English, 1–3 words per sign, positive, tied to the scene. |

## AVOID (copy verbatim)

```
Avoid: shading, grayscale, gradients, any color, cross-hatching, sketchy or rough lines, photorealism, shapes too tiny to color, any text other than the signs listed in the Text line, watermark, signature.
```

## Example 1: `ร้านกาแฟ ระดับ 3` (type `ROOM`)

ประเภท: ในร่ม 1 คน · ระดับ: 3 Maximalist · ตัวละคร: สาวผมมวยสองข้าง ใส่ผ้ากันเปื้อนลายเดซี่ · สัตว์: แมวขาวนอนบนกระสอบเมล็ดกาแฟ · ข้อความ: "But first, coffee"

```
Black-and-white coloring page for teens and adults, portrait 3:4, enclosed in a thin rectangular black border.
Line style: cute kawaii cartoon, clean bold uniform black outlines, smooth rounded lines, every shape fully closed for coloring. Pure white fill everywhere: no shading, no gray, no gradients, no hatching, no color. Only the eye pupils and any chalkboard sign are solid black (chalkboard lettering stays white), with small white highlights in the eyes.
Mood: cozy, calm, cheerful.

Composition: three layers. A background across the top, the main character and a sleepy pet in the middle, and a foreground of themed objects along the bottom edge. The character's face is the focal point.

Detail level 3 of 4 – Maximalist: a richly decorated scene with patterns on nearly everything (gingham, plaid, polka dots, stripes, little flowers, leaf veins) and almost no empty space. Objects overlap and fill every corner, and small motifs (hearts, stars, five-petal flowers, tiny bears, bows) and tiny items are tucked into every gap. Shapes stay large enough to color with colored pencils or markers.

Scene: a tiny cozy coffee shop counter with a big arched window and a chalkboard menu.
Characters: a cheerful young girl with two hair buns and soft bangs, big round sparkly eyes, a small smile and tiny blush lines, wearing a barista apron decorated with little daisies over a striped shirt, pouring latte art into a cup, with her face in the upper half of the page.
Companion: a fluffy white cat curled up asleep on a sack of coffee beans.
Background: an arched window showing a street with awnings and lamp posts, with a shelf of jars and mugs, string lights, hanging plants, a wall clock, a chalkboard menu and a framed picture of a coffee cup.
Foreground: an espresso machine, a pour-over kettle, a coffee grinder, stacked mugs with hearts, croissants, a cake stand with strawberry cake, a cookie jar, a milk pitcher, a bowl of sugar cubes, a tip jar, a menu card, a gingham napkin, a plaid tea towel, with potted ferns in the bottom corners.
Hidden objects: tuck tiny coffee beans, a teaspoon, a bear-shaped cookie, a heart-shaped donut, a paper star and a sleeping mouse into gaps around the page.
Text: a small chalkboard sign on the counter reads "But first, coffee" in rounded hand-lettering with a small heart.

Avoid: shading, grayscale, gradients, any color, cross-hatching, sketchy or rough lines, photorealism, shapes too tiny to color, any text other than the signs listed in the Text line, watermark, signature.
```

## Example 2: `ลอนดอน ระดับ 4` (type `STREET`, outdoors by nature)

ประเภท: หน้าร้าน/ถนน · ระดับ: 4 Extreme Detail · ตัวละคร: คอร์กี้ใส่ผ้าพันคอลายสก็อต · สัตว์: นกตัวกลมเกาะเสาไฟ · ข้อความ: "CAFE", "LONDON 12", "Tea time"

The code block is BASE STYLE, the `STREET` TYPE block and the level 4 LEVEL block, then this SCENE
block, then AVOID:

```
Scene: a cobblestone London street corner with a café, a red double-decker bus and a telephone box, Big Ben and a Ferris wheel in the distance.
Characters: a fluffy corgi puppy in a plaid scarf sitting at the front, wagging its tail, with big round sparkly eyes and a small smile.
Companion: a small round bird perched on a lamp post.
Background: the Big Ben tower, a Ferris wheel, a hot-air balloon, rows of townhouses with arched windows, a Union Jack flag, a striped café awning, hanging flower baskets, ivy on the walls, puffy clouds and a second street lamp.
Foreground: a bicycle with a flower basket, two stacked suitcases with stickers, a camera, a closed umbrella, a takeaway cup with a heart, a bench with a heart cushion, a bucket of tulips, iron railings, a post box, an A-frame chalkboard, flower pots, a hat box, a folded paper map, a teddy bear, a biscuit tin and a teapot, with flowers in the bottom corners.
Hidden objects: tuck a tiny cat in a window, a mouse, a snail, a ladybug, a butterfly, a key, a star, a heart, a paper airplane, an acorn, a feather, a mushroom, a tiny crown, a button and a pencil stub into gaps around the page.
Text: a shop sign reads "CAFE", a bus destination board reads "LONDON 12", and the A-frame chalkboard reads "Tea time", each in rounded hand-lettering with a small heart.
```

## Common mistakes

| Mistake | Effect | Fix |
|---|---|---|
| Rewording BASE STYLE, a TYPE block or a LEVEL block | Pages in a series stop looking like one book | Copy them verbatim every time |
| Item counts that do not match the level | Level 1 looks crowded, or level 4 looks sparse | Use the counts in the level table |
| Vague objects ("cafe things") | The model leaves empty space | Name each object |
| More signs than the level allows, or long sign text | Misspelled letters in the image | Keep to the sign counts and 1–3 words each |
| Putting a girl in a `STREET` scene nobody asked people for | The page drifts from the saved style | Use an animal, snowman or plush hero |
