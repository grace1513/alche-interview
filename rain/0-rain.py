
#!/usr/bin/python3
"""
Calculate the amount of rainwater retained between walls.
"""


def rain(walls):
    if not walls:
        return 0

    total_water = 0
    left_max = []
    right_max = []

    maximum = 0

    # Find the maximum wall height from the left
    for wall in walls:
        maximum = max(maximum, wall)
        left_max.append(maximum)

    maximum = 0

    # Find the maximum wall height from the right
    for wall in reversed(walls):
        maximum = max(maximum, wall)
        right_max.append(maximum)

    right_max.reverse()

    # Calculate the trapped water at each position
    for i in range(len(walls)):
        water = min(left_max[i], right_max[i]) - walls[i]

        if water > 0:
            total_water += water

    return total_water

