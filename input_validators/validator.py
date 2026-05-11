import sys
import re


def exit_error(message):
    print(message, file=sys.stderr)
    sys.exit(43)


line = sys.stdin.readline()
if not re.match(r"^[1-9][0-9]* [1-9][0-9]*\n$", line):
    exit_error("Expected two positive integers on line 1")

parts = line.split()
n = int(parts[0])
b = int(parts[1])

if n < 1 or n > 50:
    exit_error(f"N={n} out of range [1, 50]")
if b < 1 or b > 1000:
    exit_error(f"B={b} out of range [1, 1000]")

for i in range(n):
    line = sys.stdin.readline()
    if not line:
        exit_error(f"Expected castle {i}, hit EOF")

    if not re.match(r"^[a-z]+ [1-9][0-9]* [1-9][0-9]* [1-9][0-9]*\n$", line):
        exit_error(f"Invalid castle header on castle {i}")

    parts = line.split()
    name = parts[0]
    cost = int(parts[1])
    v = int(parts[2])
    e = int(parts[3])

    if len(name) > 20:
        exit_error(f"Castle name too long: {name}")
    if cost < 1 or cost > b:
        exit_error(f"Cost {cost} out of range [1, {b}]")
    if v < 2 or v > 15:
        exit_error(f"V={v} out of range [2, 15]")
    if e < 1 or e > 40:
        exit_error(f"E={e} out of range [1, 40]")

    for j in range(e):
        eline = sys.stdin.readline()
        if not eline:
            exit_error(f"Expected edge {j} of castle {i}, hit EOF")
        if not re.match(r"^(0|[1-9][0-9]*) (0|[1-9][0-9]*) [1-9][0-9]*\n$", eline):
            exit_error(f"Invalid edge format on castle {i}, edge {j}")

        eparts = eline.split()
        u = int(eparts[0])
        ev = int(eparts[1])
        cap = int(eparts[2])

        if u < 0 or u >= v:
            exit_error(f"u={u} out of range [0, {v-1}]")
        if ev < 0 or ev >= v:
            exit_error(f"v={ev} out of range [0, {v-1}]")
        if u == ev:
            exit_error(f"Self-loop: u=v={u}")
        if cap < 1 or cap > 100:
            exit_error(f"cap={cap} out of range [1, 100]")

if sys.stdin.readline() == "":
    sys.exit(42)
else:
    exit_error("Trailing content after input")
