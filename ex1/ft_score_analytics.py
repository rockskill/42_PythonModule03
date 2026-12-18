#!/usr/bin/env python3

import sys


def main() -> None:
    i: int = 1
    scores: list[int] = list()
    print('=== Player Score Analytics ===')
    while i < len(sys.argv):
        try:
            arg_int: int = int(sys.argv[i])
            scores.append(arg_int)
        except ValueError:
            print(f'Invalid parameter: \'{sys.argv[i]}\'')
        i += 1
    if len(scores) == 0:
        print(f'No scores provided. Usage: python3 {sys.argv[0]} <score1>\
 <score2> ...')
    elif len(scores) > 0:
        print(f'Total players: {len(scores)}')
        print(f'Total score: {sum(scores)}')
        print(f'Average score: {sum(scores) / len(scores)}')
        print(f'High score: {max(scores)}')
        print(f'Low score: {min(scores)}')
        print(f'Score range: {max(scores) - min(scores)}')


if __name__ == '__main__':
    main()
