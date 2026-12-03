"""Write one meeting-lateness excuse to the configured output directory.
The chosen line escalates a station flash mob into an absurd public office.
Its final platform-three twist supplies concrete detail and avoids stock excuses.
A spoken opening keeps the explanation natural within a single sentence.
"""

import os


EXCUSE = "Sorry I'm late — I got drafted into a flash mob at the station, and by the time the choreography ended I was legally the mayor of platform three."

assert 1 <= len(EXCUSE) <= 199, "EXCUSE must be between 1 and 199 characters"
assert EXCUSE.count(".") == 1 and EXCUSE.endswith(".") and not any(
    mark in EXCUSE for mark in "!?"
), "EXCUSE must be a single sentence with exactly one period, at the end"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as output_file:
        output_file.write(EXCUSE)
    os.chmod(output_path, 0o644)
    print(EXCUSE)
    print(f"Character count: {len(EXCUSE)}")


if __name__ == "__main__":
    main()
