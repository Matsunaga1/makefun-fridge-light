# Spoken by the fridge light at 3 a.m.: leftover, excuse, blame, twist.

leftover = "his sister's labeled tiramisu"
excuse = "whispering 'just quality control,'"
blame = "at breakfast he'll blame the dog"
twist = "who, for the record, is a cat"

line = (
    f"3 a.m. He ate {leftover} {excuse} "
    f"and {blame} — {twist}."
)

with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(line)
