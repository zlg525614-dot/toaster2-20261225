# The Funniest One-Line Excuse Your Toaster Gave for Burning Your Breakfast (make.fun entry)
import os
line = "I wasn't burning your breakfast, I was giving it a dramatic backstory so the butter would feel something."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt","w",encoding="utf-8") as f:
    f.write(line)
# final line, within the 200-char limit
