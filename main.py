"""Write the keys' one-sentence excuse to /output/entry.txt."""

import os

EXCUSE = (
    "In our defence, we were jangling toward the door when the laundry "
    "basket blocked us, your coat pocket felt like a hammock, and then "
    "the lock clicked like it had decided for everyone."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 200
    assert EXCUSE.endswith(".") and EXCUSE.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
