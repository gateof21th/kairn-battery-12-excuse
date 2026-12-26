import os

LINE = "I didn't die at 12%. That's my emergency fund, and you're not an emergency."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
