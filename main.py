# Write the make.fun contest entry.
import os
from pathlib import Path

TEXT = "Can't make the meeting. My neighbor said, 'Hold the ladder a sec.' He's on his second coat."


def main():
    output = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes((TEXT + "\n").encode("utf-8"))
    print(len(TEXT))


if __name__ == "__main__":
    main()
