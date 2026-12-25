# Toaster excuse, one line, written to the gate file.
import os

ENTRY = (
    "I wasn't burning your breakfast, I was giving it a dramatic "
    "backstory so the butter would feel something."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
# gate: UTF-8 text, one sentence, under 200 characters
