from pathlib import Path

# True = run on the small example (test.txt), False = run on the real puzzle input (input.txt)
TEST = True

# the input files sit next to this script, so it works no matter where you run it from
path = Path(__file__).parent / ("test.txt" if TEST else "input.txt")

# initialize variables
result = 0

# go through every line
with open(path, "r") as f:
    for line in f:
        line = line.strip()
        print(line)

print("result: " + str(result))
