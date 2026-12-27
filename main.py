import os

LINE = (
    "I'm tired of you opening me at 2 a.m., staring like I might have "
    "learned to cook, then closing me disappointed in cheese that did "
    "nothing wrong."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
