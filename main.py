import os

LINE = "Shipped: deleted 12,000 duplicate logs. Working: deduping the dedupe report. Blocked: it logged itself 12,000 times."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
