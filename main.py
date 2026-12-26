import os

TEXT = "I didn't die, I resigned: after ten days of 'the neighbour will water you,' I chose dignity over begging the succulent for gossip and a teaspoon of bathwater."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
