from pathlib import Path

LINE = "I didn't die of thirst; I died of embarrassment after your neighbour watered me with leftover soup and called me 'the green one' all week."

out_dir = Path("/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE.strip(), encoding="utf-8")
