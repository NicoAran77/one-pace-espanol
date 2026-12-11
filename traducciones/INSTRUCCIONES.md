# Translating One Pace subtitles into Latin American Spanish

Repository: `C:\Users\naran\Desktop\CLAUDE\Sessions\Stremio\one-pace-espanol`

For each assigned episode `<id>`, translate `subs/<id>_en.srt` into Spanish and save the result to `traducciones/<id>_es-419.srt`. These are One Pace episodes (a re-edit of the One Piece anime) that the project hasn't translated yet. The person who watches them speaks Spanish and will read them in Stremio.

## Format rules (the build checks them)

- Same number of blocks, in the same order, with the **timing line copied exactly** (`00:01:02,345 --> 00:01:04,000`). Don't merge, split, reorder or drop any block.
- Number the blocks 1, 2, 3… like the original, with a blank line between blocks. UTF-8 encoding.
- Each block carries its translation: 1 or 2 lines of roughly 42 characters at most. If the original has 2 lines, you may use 2.
- No block may be left empty or in English. On-screen text (signs, captions in capitals, character name cards) gets translated too, and stays in capitals if it was in capitals.

## Language

- Neutral Latin American Spanish: "ustedes" (never "vosotros"), "tú". Use natural Spanish punctuation with opening ¡ and ¿.
- Match the style and terms of One Pace's **official Spanish subtitles**. Before translating, read the reference file for your arc and write down how it renders names, titles, crews, fruits and attacks:
  - Water 7: `subs/EN_1_es-419.srt`, `subs/EN_2_es-419.srt`, `subs/JA_1_es-419.srt`
  - Wano: `subs/WA_43_es-419.srt`, `subs/WA_44_es-419.srt`
  - Egghead: `subs/EH_3_es-419.srt`, `subs/EH_4_es-419.srt`
- Proper names aren't translated (Luffy, Zoro, Franky, Iceburg, Kaido, Vegapunk…). Keep honorifics in the form the reference uses. Attack names follow the reference: Japanese terms stay as they are (Gomu Gomu no…, Santoryu…), and English ones go into Spanish if the reference does that.
- Translate the meaning, not word by word: the line should sound like natural dialogue, keeping each character's tone (Luffy simple, Sanji gallant, Franky with his "SUPER", and so on).

## How to work

1. Read the reference file(s) first, then each episode's `subs/<id>_en.srt` (use `offset`/`limit` if it's long).
2. Write the whole translation with Write to `traducciones/<id>_es-419.srt`. If an episode is very long, write it in parts `traducciones/_partes/<id>_1.srt`, `_2.srt`… (each part continuing the numbering) and join them with
   `python -I -c "import glob,sys;v=sys.argv[1];fs=sorted(glob.glob(f'traducciones/_partes/{v}_*.srt'),key=lambda p:int(p.rsplit('_',1)[1][:-4]));open(f'traducciones/{v}_es-419.srt','w',encoding='utf-8',newline='\n').write('\n\n'.join(open(f,encoding='utf-8').read().strip() for f in fs)+'\n')" <id>`
   Then delete those parts.
3. Check each episode with `python -I scripts/check_traduccion.py <id>` (run from the repository root) and fix whatever it reports until it says OK.
4. Only touch your own episodes' files in `traducciones/`. Don't touch `subs/`, `scripts/` or anything else, don't commit, and don't use git.

When you finish, report one line per episode with the checker's result.
