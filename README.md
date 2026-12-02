# sovle_th

A small archive of Python solutions to programming exercises (the repository description is "Archive programming th for me"). Each exercise is in its own folder, and each script reads its input from standard input.

## Contents

| Folder | What the script does |
| --- | --- |
| `abc/` | Reads three integers and a string of `A`, `B`, `C`; sorts the numbers and prints them in the order requested by the letters (A = smallest, B = middle, C = largest). |
| `herman/` | Reads a radius and prints the circle area (pi * r^2) and r^2 * 2, both with 6 decimal places. |
| `reseto/` | Reads two integers `a b` and prints a tuple with pi * b^2 and 2 * b^2 (the first argument is currently unused). |

## Tech Stack

- Python 3, standard library only

## Usage

```bash
echo "5 1 3
ABC" | python abc/solve.py
echo "7" | python herman/solve.py
echo "7 8" | python reseto/sovel.py
```

TODO: add the original problem statements, since they are not included in the repository.
