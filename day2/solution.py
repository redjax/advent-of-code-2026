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
    your job is to rearrange the colors in the robot's program so that each color causes the robot to move as far as possible. For example, suppose the robot had an initial program of rybryb:

    The robot starts at a red waypoint.
    The first instruction in the rearranged program could be r (distance 6), y (distance 2), or b (distance 4), so the first instruction should be r.
    The next instruction could again be r (distance 6), y (distance 2), or b (distance 4), so the next instruction should be r.
    Next, there are no more r instructions left to use; the options are y (distance 2) or b (distance 4). So, the next instruction should be b.
    Now, the options are b (distance 6) or y (distance 4), so the next instruction should again be b.
    Finally, the only instructions left are all y, so the last two instructions will both be y (distance 4, then distance 6).

    So, the program rybryb could be rearranged into rrbbyy, giving a total distance of 32.

    Here are a few more examples:

        The program vrvbvg could be rearranged into rvvvbg, a total distance of 33.
        The program groovyyoyo could be rearranged for a total distance of 55.
        The program roygbvroygbvroygbv could be rearranged for a total distance of 103.

    Use the Elves' trick to rearrange the instructions in the program. Starting at a red waypoint, what distance would the rearranged program cause the robot to travel?
"""

from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
INPUTS_FILE = SCRIPT_DIR / "inputs.txt"

if not INPUTS_FILE.exists():
    raise FileNotFoundError(f"Inputs file not found at path: {INPUTS_FILE}")

## Robot moves through colors in this order
COLOR_PATTERN = "roygbv"
INSTRUCTIONS: list[str] = []

with open(INPUTS_FILE, "r") as f:
    INSTRUCTIONS = list(f.read().strip())

# print(f"Instructions: {instructions}")


def calculate_distance(current_position: int, next_position: int) -> int:
    if current_position == next_position:
        return 6
    else:
        distance = (next_position - current_position) % 6
        return distance


def get_color_position(color_pattern: str, instruction: str) -> int:
    return color_pattern.index(instruction)


def find_total_movement(
    instructions: list[str], color_pattern: str = COLOR_PATTERN
) -> int:
    movement = 0
    current_position = 0

    for instruction in instructions:
        next_position = get_color_position(color_pattern, instruction)
        distance = calculate_distance(current_position, next_position)

        movement += distance
        current_position = next_position
        # print(f"Moving {movement}")

    return movement


def find_farthest_movement(color_pattern: str, instructions: list[str]):
    movement = 0
    current_position = 0

    _instructions: list[str] = instructions.copy()

    while _instructions:
        best_distance = 0
        best_instruction = None
        best_position = None

        for instruction in _instructions:
            ## Get next position and distance from current position
            next_position = get_color_position(color_pattern, instruction)
            distance = calculate_distance(current_position, next_position)

            ## Check if this is the greatest distance so far
            if distance > best_distance:
                best_distance = distance
                best_instruction = instruction
                best_position = next_position

        current_position = best_position
        movement += best_distance

        ## Remove best instruction from list
        _instructions.remove(best_instruction)

    return movement


total_movement = find_total_movement(INSTRUCTIONS)
print(f"Part 1 (total movement): {total_movement}")

farthest_movement = find_farthest_movement(COLOR_PATTERN, INSTRUCTIONS)
print(f"Part 2 (farthest movement): {farthest_movement}")
