import os

TEXT = "I didn't die of thirst; I died of embarrassment after your neighbour watered me with leftover soup and called me 'the green one' all week."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
