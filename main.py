import os

LINE = (
    "It's my wedding song plus a number, so yes, I'm standing here "
    "humming at the login screen like it might sing back."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
