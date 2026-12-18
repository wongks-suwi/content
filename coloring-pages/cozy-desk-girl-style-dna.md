# Style DNA: ภาพระบายสี "Plan a better you" (เด็กผู้หญิงใส่หูฟัง โต๊ะทำงานแสนอบอุ่น)

แกะจากภาพต้นฉบับที่สร้างด้วย GPT เพื่อใช้สร้างภาพใหม่ในสไตล์เดียวกันเป็นซีรีส์
พรอมต์ทั้งหมดเขียนเป็นภาษาอังกฤษ เพราะโมเดลภาพทำตามได้แม่นกว่า ส่วนคำอธิบายเป็นภาษาไทย

> **ชื่อสไตล์:** Extreme Maximalist, Hidden Objects, Almost No Empty Spaces
>
> **ใช้งานแบบพิมพ์สั้น (เวอร์ชันล่าสุด):**
> - ใน ChatGPT: ตั้งค่าตาม [chatgpt-instructions.md](chatgpt-instructions.md) แล้วพิมพ์แค่ชื่อฉาก
> - ใน Claude Code (repo นี้): พิมพ์ `/coloring-page ร้านกาแฟ` (skill อยู่ที่ `.claude/skills/coloring-page/SKILL.md`)
>
> ไฟล์นี้เป็นบันทึกการแกะ DNA ครั้งแรก (เฉพาะฉากในร่มที่มีเด็กผู้หญิง 1 คน) ส่วนพรอมต์ที่ใช้งานจริงให้ยึดตามสองไฟล์ข้างบน
>
> ต่อมาเพิ่มประเภทฉากอีก 3 แบบจากภาพตัวอย่าง 12 ภาพ: หลายคน, หน้าร้าน/ถนน และสัตว์เป็นตัวละคร (ดูรายละเอียดใน `chatgpt-instructions.md`)

---

## 1. DNA ทั้ง 7 ชั้น

| ชั้น | ลักษณะในภาพต้นฉบับ | คีย์เวิร์ดที่ต้องใส่ในพรอมต์ |
|---|---|---|
| **1. รูปแบบหน้า** | แนวตั้งราว 3:4 มีเส้นกรอบสี่เหลี่ยมบางรอบภาพ พื้นขาวล้วน | `black-and-white coloring page`, `portrait 3:4`, `thin rectangular black border` |
| **2. เส้น** | เส้นดำหนาเท่ากันทั้งภาพ เรียบ ปลายมน คล้ายเวกเตอร์ ทุกรูปทรงปิดสนิท ไม่มีแรเงา ไม่มีสีเทา มีสีดำทึบแค่ที่ตาดำ (มีจุดไฮไลต์สีขาว) | `clean bold uniform black outlines`, `closed shapes`, `no shading, no gray`, `solid black only in eye pupils` |
| **3. สไตล์ตัวละคร** | คาวาอี้กึ่งจิบิ หัวโต ตากลมโตเป็นประกาย ยิ้มเล็ก ๆ มีขีดแก้มแดง ผมยาวลอนมีหน้าม้า | `cute kawaii cartoon girl`, `big round sparkly eyes`, `tiny blush lines`, `long wavy hair with bangs` |
| **4. องค์ประกอบภาพ** | แบ่ง 3 ชั้น: ฉากหลัง (หน้าต่าง/ผนัง/ชั้นวาง) → ตัวละคร + แมว (กลาง) → ข้าวของบนโต๊ะล้อมขอบล่าง หน้าตัวละครอยู่ช่วงบนค่อนซ้าย ภาพแน่นทุกตารางนิ้ว ไม่มีที่ว่าง | `densely packed`, `no large empty spaces`, `overlapping objects`, `face as the focal point` |
| **5. ลายและโมทีฟซ้ำ** | หัวใจ ดาว ดอกไม้ 5 กลีบ หมี โบว์ ลายตาราง/ลายสก็อต ทิวลิป ต้นสนจิ๋ว เมฆ | `hearts, stars, five-petal flowers, bows, gingham and plaid patterns` |
| **6. ข้อความ** | ข้อความสั้นสร้างแรงบันดาลใจ 1 ประโยค ตัวเขียนมือทรงมน บนกระดาษโน้ตที่หนีบด้วยคลิป + หัวใจ | `a paper note that reads "..." in rounded hand-lettering with a small heart` |
| **7. อารมณ์ / ธีม** | อบอุ่น ผ่อนคลาย ฟีล lo-fi นั่งเรียน/วางแผนชีวิต ดูแลตัวเอง | `cozy, calm, motivational mood` |

**ระดับความละเอียด:** ปานกลางถึงสูง ชิ้นส่วนส่วนใหญ่ใหญ่พอให้ระบายด้วยสีไม้หรือปากกาเมจิกได้ เหมาะกับวัยรุ่นและผู้ใหญ่

**ลายตาราง (gingham/plaid)** บนผ้าม่าน กระบอกปากกา กระเป๋าดินสอ และปกหนังสือ คือส่วนที่ทำให้ภาพมี "ช่องเล็ก ๆ ให้ระบาย" และเป็นเอกลักษณ์ของสไตล์นี้ ควรใส่ทุกครั้ง

---

## 2. Master Prompt (สร้างภาพต้นฉบับขึ้นใหม่)

```
A black-and-white coloring page for teens and adults, portrait 3:4, enclosed in a thin rectangular black border. Cute kawaii cartoon style with clean, bold, uniform black outlines, smooth rounded lines, and every shape fully closed for coloring. Pure white fill everywhere: no shading, no gray, no gradients, no hatching, no color. Only the eye pupils are solid black, with small white highlights.

Scene: a cozy study corner. A cheerful young girl with long wavy hair and soft bangs, big round sparkly eyes, a small smile and tiny blush lines on her cheeks, wears large over-ear headphones with a heart on the ear cup. She sits at a desk, resting her chin on one hand and gazing upward dreamily. She wears an oversized knit sweater with ribbed cuffs, decorated with simple five-petal flowers.

On the right, a chubby striped tabby cat sleeps curled up on a stack of hardcover books decorated with plaid, hearts and little pine trees.

Background: a large window showing a small village with peaked-roof houses, round bushy trees, puffy clouds and hanging stars; a gingham curtain tied back with a big bow on the left; a scalloped pendant lamp at the top left; a wall shelf at the top right with a bunny plush, a jar tied with a bow and a row of books; a trailing pothos plant hanging down the right edge. On the wall, a large paper note held by a binder clip reads "Plan a better you" in rounded hand-lettering with a small heart, surrounded by a checklist, small polaroid photos and tiny stars.

Foreground desk, filled edge to edge: an open spiral planner with a grid calendar and a checkbox to-do list, a laptop with a bear sticker, a gingham pencil cup with a bow holding pens and a ruler, scissors, a plaid pencil pouch with a bear face, an iced drink with a straw and a heart on a coaster, a small bear figurine wearing a scarf, a mushroom lamp with flower spots, a candle in a jar, washi tape rolls with hearts, a cupcake with a cherry, small gift boxes, polaroid photos, tulips in a vase, and leafy potted plants in the bottom corners.

Composition: densely packed, every area filled with cute objects and small decorative motifs (hearts, stars, tiny flowers), overlapping objects, no large empty spaces. The girl's face sits in the upper-left center as the focal point. Medium detail: shapes large enough to color with colored pencils or markers. Calm, cozy, motivational mood.

Avoid: shading, grayscale, gradients, any color, cross-hatching, sketchy or rough lines, photorealism, tiny unreadable details, extra text besides the note, watermark, signature.
```

---

## 3. Template สำหรับทำเป็นซีรีส์

เปลี่ยนเฉพาะส่วนในวงเล็บ `[ ]` ส่วนอื่นคือ DNA ที่ต้องคงไว้ทุกภาพ เพื่อให้ทั้งชุดดูเป็นเล่มเดียวกัน

```
A black-and-white coloring page for teens and adults, portrait 3:4, enclosed in a thin rectangular black border. Cute kawaii cartoon style with clean, bold, uniform black outlines, smooth rounded lines, and every shape fully closed for coloring. Pure white fill everywhere: no shading, no gray, no gradients, no hatching, no color. Only the eye pupils are solid black, with small white highlights.

Main character: a cheerful young girl with [HAIR], big round sparkly eyes, a small smile and tiny blush lines, wearing [OUTFIT + simple pattern], [POSE / ACTION] in [PLACE].
Companion: [PET] [WHAT IT IS DOING] on [OBJECT].
Background: [WINDOW VIEW OR WALL], with [3–4 DECOR ITEMS], small hearts and stars scattered around.
Foreground: filled edge to edge with [6–10 SMALL THEMED OBJECTS], at least two items with gingham or plaid patterns, and leafy potted plants in the bottom corners.
A [NOTE / SIGN / BANNER] reads "[SLOGAN, 5 WORDS OR FEWER]" in rounded hand-lettering with a small heart.

Composition: densely packed, overlapping objects, no large empty spaces, the girl's face in the upper half as the focal point. Medium detail. [MOOD] mood.

Avoid: shading, grayscale, gradients, any color, cross-hatching, sketchy lines, photorealism, tiny unreadable details, extra text, watermark, signature.
```

### ตัวอย่างการเติม Template

| ธีม | ตัวละคร / ท่าทาง | สัตว์เลี้ยง | ข้าวของเด่น | ข้อความ |
|---|---|---|---|---|
| คืนคริสต์มาส | ผมเปียสองข้าง ใส่สเวตเตอร์ลายกวางเรนเดียร์ กำลังห่อของขวัญข้างเตาผิง | ลูกแมวนอนในกล่องของขวัญ | ไฟประดับ ถุงเท้าคริสต์มาส โกโก้มาร์ชเมลโลว์ คุกกี้ขิง ต้นคริสต์มาสจิ๋ว หน้าต่างเห็นหิมะตก | "Merry & Bright" |
| วางเป้าหมายปีใหม่ | ผมบ็อบ ใส่ชุดนอนลายดาว นั่งเขียนแพลนเนอร์บนเตียง | หมาคอร์กี้นอนบนหมอน | ปฏิทินปีใหม่ สติกเกอร์ ปากกาไฮไลต์ แก้วชา นาฬิกาปลุก ลูกโป่ง | "Hello new chapter" |
| วันฝนตก อ่านหนังสือ | ผมยาวตรง ห่มผ้าห่มลายสก็อต นั่งริมหน้าต่าง อ่านหนังสือ | แมวนอนบนขอบหน้าต่าง | ร่ม รองเท้าบูท กาน้ำชา ขนมปังปิ้ง กองหนังสือ หยดฝนบนกระจก | "Slow down & breathe" |
| อบขนม | ผมมวยสูง ใส่ผ้ากันเปื้อนลายสตรอว์เบอร์รี นวดแป้งในครัว | กระต่ายนั่งในชามผสม | คัพเค้ก ที่ตีไข่ ไม้นวดแป้ง โหลคุกกี้ ถุงมือกันร้อน ผลไม้ | "Bake happy" |
| ปลูกต้นไม้ | ผมหางม้า ใส่หมวกฟาง เอี๊ยมลายดอกไม้ รดน้ำต้นไม้บนระเบียง | เต่าตัวเล็กข้างกระถาง | บัวรดน้ำ กระถาง ซองเมล็ด ผีเสื้อ เห็ด กระบองเพชร | "Grow at your own pace" |

---

## 4. เทคนิคใช้กับ ChatGPT ให้ได้ภาพนิ่งและสไตล์ตรงทั้งชุด

1. **แนบภาพต้นฉบับไปด้วยทุกครั้ง** แล้วขึ้นต้นพรอมต์ว่า
   `Use the attached image as the exact line-art style reference (line weight, kawaii proportions, density, border). Create a NEW scene: ...`
   วิธีนี้คุมสไตล์ได้ดีกว่าการใช้คำบรรยายอย่างเดียว
2. **ถ้าภาพออกมามีเงาหรือสีเทา** ให้สั่งต่อในแชตเดิมว่า
   `Same image, but convert to pure black line art on white. Remove all gray and shading.`
3. **ข้อความ** ควรสั้นไม่เกิน 5 คำ และตรวจตัวสะกดทุกครั้ง ถ้าผิดให้สั่งแก้เฉพาะข้อความ
4. **แก้ทีละจุด** เช่น `same, but fewer objects on the desk` หรือ `same, but make the shapes bigger for kids` อย่าเขียนพรอมต์ใหม่ทั้งหมด
5. **ปรับความยากได้ตามกลุ่มผู้ซื้อ**
   - เด็ก: `simple, large shapes, thick lines, fewer objects`
   - ผู้ใหญ่: `more intricate details, more pattern fills`
6. **จุดที่ต้องตรวจก่อนใช้จริง:** นิ้วมือเกินหรือหาย เส้นที่ไม่ปิด (ระบายแล้วสีจะล้น) และวัตถุที่ซ้อนกันจนอ่านไม่ออก

---

## 5. ถ้าจะนำไปขายหรือพิมพ์

- **ขนาดภาพ:** ChatGPT สร้างภาพแนวตั้งได้ที่ 1024×1536 (2:3) ส่วนกระดาษ Letter 8.5×11" หรือ A4 ใกล้เคียง 3:4 ให้เติมขอบขาวหรือครอป แล้วอัปสเกลเป็น 300 dpi (Letter = 2550×3300 px)
- **เส้นคมขึ้น:** แปลงเป็นเวกเตอร์ (เช่น Illustrator Image Trace หรือ Vectorizer) ก่อนพิมพ์ เส้นจะคมและไม่แตก
- **Amazon KDP** กำหนดให้แจ้งว่าใช้ AI สร้างเนื้อหาตอนอัปโหลด Etsy ก็ให้ระบุในรายละเอียดสินค้าเช่นกัน
- **ลิขสิทธิ์:** ไม่ใส่ตัวละครหรือโลโก้ของแบรนด์ที่มีอยู่จริงในพรอมต์ ใช้คำบรรยายสไตล์แทน (แบบในไฟล์นี้)
