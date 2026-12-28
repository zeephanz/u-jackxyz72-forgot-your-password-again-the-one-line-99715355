import os

LINE = "Past me changed it at 2 a.m. to something 'unhackable' and left no note, so apparently I live with a very smug stranger."

def main():
    for path in ("/output/entry.txt", "./entry.txt"):
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE)
            break
        except OSError:
            continue
    print(LINE)

if __name__ == "__main__":
    main()
