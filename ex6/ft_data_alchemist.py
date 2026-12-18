#!/bin/env/python3

import random


def main() -> None:
    print('=== Game Data Alchemist ===\n')

    players: list[str] = [
        'Alice',
        'bob',
        'Charlie',
        'dylan',
        'Emma',
        'Gregory',
        'john',
        'kevin',
        'Liam'
    ]

    print(f'Initial list of players: {players}')
    players_capitalized: list[str] = []
    players_capitalized = [player.capitalize() for player in players]
    print(f'New list with all names capitalized: {players_capitalized}')
    players_capitalized_only: list[str] = []
    players_capitalized_only = [
        player.capitalize()
        for player in players if player.capitalize() == player
    ]
    print(f'New list with capitalized names only: {players_capitalized_only}')
    print()
    players_scores: dict[str, int] = dict(
        (player, random.randint(0, 1000)) for player in players_capitalized
    )
    print(f'Score dict: {players_scores}')
    total_score = sum(players_scores.values())
    average_score = round(total_score / len(players_scores), 2)
    print(f'Score average is\
 {average_score}')
    high_scores: dict[str, int] = dict(
        (player, players_scores[player])
        for player in players_scores if players_scores[player] > average_score
    )
    print(f'High scores: {high_scores}')


if __name__ == '__main__':
    main()
