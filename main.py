"""Write the umbrella's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I was gone before the rain started — I eloped with the coat stand; "
    "he holds me upright and never shakes me over the sink."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
