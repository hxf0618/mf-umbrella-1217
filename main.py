"""Write the one-line entry to /output/entry.txt."""
import os

# Revision: bureaucratic 'filed for transfer' lands harder than 'resigned'.
LINE = 'I did not vanish - I accepted a permanent post in a taxi after you used me as a sword, a cane, and once, salad tongs; even my ribs filed for transfer.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
