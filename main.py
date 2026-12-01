# One-line entry for make.fun's "Name the AI-Run Wi-Fi Network" bounty.
# The program writes a single line (the network name) to /output/entry.txt,
# where the sealed scorer checks it is 1..159 characters and the judge reads it.

import os

NAME = "Dad_Throttled_To_240p (until he apologizes to the fridge)"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NAME)
    print(NAME)


if __name__ == "__main__":
    main()
