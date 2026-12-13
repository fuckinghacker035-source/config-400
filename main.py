import os

LINE = "Mostly comments explaining why the other 12 lines are enterprise-ready, plus a fallback greeting in case 'hello' gets deprecated."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
