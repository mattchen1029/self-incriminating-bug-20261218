# One bug-report subject line (<=200 chars) where the reporter is at fault.
import os

LINE = "Please fix ASAP: app won't open since I uninstalled it to free up space for itself"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
