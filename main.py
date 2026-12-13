"""One-liner late excuse: trapped as a street magician's volunteer."""

import sys

EXCUSE = "Sorry I'm late — a street magician picked me as his volunteer, and you don't walk out of a card trick at 40%."


def emit():
    payload = EXCUSE + "\n"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(payload)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as handle:
            handle.write(payload)


if __name__ == "__main__":
    emit()
    sys.exit(0)
