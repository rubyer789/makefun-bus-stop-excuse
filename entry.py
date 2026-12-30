import os

sentence = (
    "I did see you waving, but my mirror was fogged with dumpling steam, "
    "my driver was racing the timetable, and by the time I found my brake "
    "you were already shrinking in the rear window."
)
print(sentence)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(sentence + "\n")
