# Pass 2: attacks and titles in Japanese

Repository: `C:\Users\naran\Desktop\CLAUDE\Sessions\Stremio\one-pace-espanol`

The files `traducciones/<id>_es-419.srt` are already translated into Spanish from `subs/<id>_en.srt`. The person watching them wants **attack names, techniques, titles and terms in Japanese**, as in the original anime, not translated into Spanish or English. The rest of the dialogue stays in Spanish.

## What to change

Go through each block of your episodes and compare it with the same block in English (same position). Wherever an attack, technique, title or term shows up, use the original Japanese name romanized, as Japanese fans and the Japanese anime use it:

- **Attacks and techniques**: the original name from the manga/anime.
  - Example: "Gum-Gum Pistol" → "Gomu Gomu no Pistol".
  - Example: "Lethal Green Star" / "Estrella Verde Letal" → "Hissatsu: Midori Boshi".
  - Example: "Three-Sword Style" → "Santouryuu".
  - Example: "Demon Slash" → "Oni Giri".
  - Example: "Thunder Bagua" → "Raimei Hakke".
  - Example: "Radical Beam" → "Radical Beam" (in Japanese it's already English).
  - Example: "Black Leg" → "Kuro Ashi".
  - Example: "Diable Jambe" stays "Diable Jambe".
  - Example: "Coup de Vent" stays.
  - Example: "Strong Right" stays.
  - If the Japanese name was already a loanword from English or French, keep it as the Japanese anime uses it (Franky's, Sanji's, Usopp's Dials, Gear 5…). Don't translate it into Spanish.
- **Titles and groups**:
  - Four Emperors / Emperor (as a title) → **Yonkou**. When it's a single person, "un Yonkou" or "el Yonkou".
  - Seven Warlords / Warlord → **Shichibukai**
  - Five Elders → **Gorosei**
  - Celestial Dragons → **Tenryuubito**
  - Worst Generation → **Saiaku no Sedai**
  - Conqueror's / Armament / Observation Haki → **Haoshoku / Busoshoku / Kenbunshoku Haki**
  - All-Stars / Superstars (King, Queen, Jack) → **Ookanban**
  - Calamities → **Sainan**
  - Flying Six → **Tobiroppo**
  - Headliners → **Shinuchi**
  - Rokushiki (Soru, Geppo, Tekkai, Shigan, Rankyaku, Kami-e) → in Japanese
  - Pacifista, Seraphim, Gifters and Pleasures stay as they are.
- **Devil fruits**: "Fruta <name in Japanese>" with the name doubled (Fruta Gomu Gomu, Fruta Ope Ope, Fruta Neko Neko modelo Leopardo, Fruta Doa Doa…). Never in English or Spanish ("Fruta de la arcilla", "Door-Door Fruit").
- Ranks (almirante, vicealmirante, capitán), crew names ("Piratas Bestia", "Piratas del Sombrero de Paja") and ordinary words stay in Spanish.

If you're not sure of a Japanese name, write the name you'd normally use for that technique in Japanese fandom. If it doesn't exist (a joke or an improvised name), leave it in Spanish.

## Rules

- Change only the text of the affected blocks. Never the numbering, the timings or the number of blocks.
- Work on your own copies in your own folder inside the scratchpad, `C:\Users\naran\AppData\Local\Temp\claude\6753a90228e74977\6861d8cf-a744-4ba6-9436-3e92f63da7d0\scratchpad\jp_<your episodes>\`. Other agents share the scratchpad, so don't write to its root.
- Write the final result to `traducciones/<id>_es-419.srt` and check it with `python -I scripts/check_traduccion.py <id>` from the repository root until it gives OK.
- Don't touch other agents' episodes, `subs/` or `scripts/`, and don't use git.

When you finish, report how many blocks you changed per episode and list the names you weren't sure about.
