# SchoolProjects

Assignments and exercises written in Python 3.

## How to run

The graphics programs use `graphics.py` (in this folder) and need Python with tkinter. Run everything from this folder so the import is found. Quote file names that contain spaces.

Console programs:

```
echo 30 | python3 A9.py              # lists the primes below the number entered
python3 Part_B.py                    # prints 119 (letter values of "Zachary Baker")
python3 RandomNumber.py              # prints 50 random numbers from 1 to 99
printf 'hello  big world\n\n' | python3 Word_Count.py   # prints 3 words
printf 'no\n1000\n1150\n5\nyes\n1300\n6\nno\n' | python3 mpg.py   # two legs: 30.0 and 25.0 MPG, trip 27.3 MPG
printf '0.2\n\n' | python3 chaos.py                   # 10 iterations of the logistic map
printf '5\n0.2\n\n' | python3 chaos2.0.py             # 5 iterations of the logistic map
```

Graphics programs (click in the window; the last click closes it):

```
python3 "Assignment 5.py"   # click two points to draw a horizontal line over a circle
python3 Assignment7.py      # three-door game: click a door, then click to close
python3 EX11.py             # click five points to draw a house, then click to close
python3 Ex_11.py            # house drawing with yellow markers at each click
python3 Ex_9.py             # click two corners of a rectangle; prints perimeter and area
```

`graphics.py` is a helper module and is not meant to be run directly.

## Notes

- Verified: every console program above ran with the sample input shown. The graphics programs were run under Xvfb with scripted mouse clicks in place of real clicks.
- `mpg.py` takes the odometer reading at the end of each leg and the gallons used, and prints MPG per leg and for the whole trip. In file mode, line 1 is the starting odometer and each later line is `odometer gallons`.
- `__pycache__/graphics.cpython-36.pyc` is a bytecode cache that was committed earlier. It can be removed from the repository.
