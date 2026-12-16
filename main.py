import os

LINE = "Sorry \u2014 I left on time, then realized my keys, my spare key, and my dignity were all still inside. Ten minutes."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
