"""https://adventofcode.com/2026/day/2

Problem:
    Part 1:
    the robot's job is to follow a long series of colorful waypoints, automatically watering, fertilizing, and weeding as it travels. The Elves are trying to figure out how far the robot's current program will take it.

    The waypoints appear in a repeating pattern of six colors: red (r), orange (o), yellow (y), green (g), blue (b), and violet (v). The robot starts at a red waypoint. So, the first few waypoints look like this:

    `roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv...`

    The robot has a program (your puzzle input) which tells it which color of waypoint to go to next. The robot always goes to the very next waypoint of the indicated color. So, if the robot were at a red waypoint, an instruction of o would cause it to travel a distance of 1 (to the waypoint directly in front of it), while an instruction of r would cause it to travel a distance of 6 before it found the next red waypoint.

    For example, using ^ to mark the robot's current position, suppose the robot had a program of obbvb:

    ```
    roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
    ^ initial robot position

    roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
    ^ robot travels distance 1 to next orange waypoint

    roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
    ^ robot travels distance 3 to next blue waypoint

    roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
    ^ robot travels distance 6 to next blue waypoint

    roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
     ^ robot travels distance 1 to next violet waypoint

    roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
    ^ robot travels distance 5 to next blue waypoint
    ```

    After these instructions, the robot has traveled a total distance of 16.

    Here are a few more examples:

        A robot with program `roygbv` would travel a total distance of 11.
        A robot with program `vbgyor` would travel a total distance of 30.
        A robot with program `vvvvvv` would travel a total distance of 35.

    However, the robot's actual program is much longer. Starting at a red waypoint, what distance would the program cause the robot to travel?

    Part 2:
"""

from pathlib import Path

script_dir = Path(__file__).resolve().parent
inputs_file = script_dir / "inputs.txt"

if not inputs_file.exists():
    raise FileNotFoundError(f"Inputs file not found at path: {inputs_file}")

## Robot moves through colors in this order
color_pattern = "roygbv"
instructions: list[str] = []

with open(inputs_file, "r") as f:
    _instructions = f.read().strip()
    for c in _instructions:
        instructions.append(c)

# print(f"Instructions: {instructions}")

movement = 0
current_position = 0

for d in instructions:
    ## Find instruction index in the pattern
    color_index = color_pattern.find(d)
    # print(f"Color index: {color_index}")

    ## Calculate forward distance to next color
    next_position = color_pattern.index(d)
    # print(f"Current position: {color_index}, Next position: {next_position}")

    ## Next color same as current, move 6 spaces to next color
    if current_position == next_position:
        movement = movement + 6
        continue

    ## Determine distance between current position and the next index
    distance = (next_position - current_position) % 6

    ## Move
    movement = movement + distance
    current_position = next_position
    # print(f"Moving {movement}")

print(f"Part 1 (total movement): {movement}")
