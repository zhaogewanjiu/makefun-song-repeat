"""The song on repeat: 'Dreams' at 1:17 a.m., 31 nights running.

One line, self-checked against the bounty cap before writing.
"""

import os

LINE = "'Dreams' by Fleetwood Mac: 31 nights this month, always at 1:17 a.m.; that bassline is the only thing in my life that reliably comes back when called, unlike my landlord."
CAP = 200


def write_entry():
    assert len(LINE) == 170, len(LINE)
    assert len(LINE) <= CAP, (len(LINE), CAP)
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    write_entry()
