#!/usr/bin/env python3

import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        try:
            # Parse the string input instead of creating tuple straight
            user_input: str = input('Enter new coordinates as floats in\
 format \'x,y,z\': ')
            if user_input:
                # Try to parse 3 valid coordinates
                if not isinstance(user_input.split(','), list) or \
                        len(user_input.split(',')) != 3:
                    print('Invalid syntax')
                    continue
                coords_str: list[str] = user_input.split(',')
            else:
                print('Invalid syntax')
                continue
            for c in range(3):
                if not isinstance(float(coords_str[c]), float):
                    raise ValueError
            x: float = float(coords_str[0])
            y: float = float(coords_str[1])
            z: float = float(coords_str[2])
            break
        except ValueError:
            print(f'Error on parameter \'{coords_str[c]}\': could not convert\
 string to float: \'{coords_str[c]}\'')
            continue
    return (x, y, z)


def main() -> None:
    print('=== Game Coordinate System ===\n')

    print('Get a first set of coordinates')
    coords: tuple[float, float, float] = get_player_pos()
    print(f'Got a first tuple: {coords}')
    print(f'It includes: X={coords[0]}, Y={coords[1]}, Z={coords[2]}')
    base: float = (coords[0] - 0.0)**2 +\
                  (coords[1] - 0.0)**2 +\
                  (coords[2] - 0.0)**2
    distance: float = math.sqrt(base)
    print(f'Distance to center: {round(distance, 4)}\n')

    print('Get a second set of coordinates')
    new_coords: tuple[float, float, float] = get_player_pos()
    print(f'Got a second tuple: {new_coords}')
    base = (new_coords[0] - coords[0])**2 +\
           (new_coords[1] - coords[1])**2 +\
           (new_coords[2] - coords[2])**2
    distance = math.sqrt(base)
    print(f'Distance between the 2 sets of coordinates: {round(distance, 4)}')


if __name__ == '__main__':
    main()
