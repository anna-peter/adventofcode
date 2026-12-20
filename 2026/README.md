# Advent of Code 2026

One folder per day: `decN/` holds the solution (`decN.java` and/or `decN.py`),
the real puzzle input (`input.txt`) and the example from the puzzle text (`test.txt`).

## Starting a new day

From this folder:

```
./new-day.sh 2       # Mac / Linux
.\new-day.ps1 2      # Windows (PowerShell)
```

That copies the templates into `dec2/` and creates empty `input.txt` / `test.txt`.
Paste the inputs in, then flip `TEST` at the top of the file to switch between them.
Part 2: copy the file to e.g. `dec2p2.java` (and rename the class), or just keep going in the same file.

## Running

Open the `2026` folder itself in VS Code, then use the Run button / F5 on the open file.

Or from the terminal, inside this folder:

```
java dec1/dec1.java
python3 dec1/dec1.py   # on Windows: python dec1/dec1.py
```
