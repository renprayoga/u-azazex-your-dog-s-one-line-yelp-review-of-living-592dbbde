#!/usr/bin/env python3
"""One-line Yelp review, written by the dog who lives here."""

LINE = (
    "★★★★☆ Walks end when his podcast does; he apologizes to the "
    "Roomba, never to the dog he stepped on. But every thunderstorm he "
    "builds me a pillow "
    "fort and climbs in. Would book again."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
