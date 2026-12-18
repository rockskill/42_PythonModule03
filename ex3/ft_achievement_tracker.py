#!/bin/env/python3

import random


def gen_player_achievement() -> set:
    achievements_list: list[str] = [
        'Boss Slayer',
        'Collector Supreme',
        'Crafting Genius',
        'First Steps',
        'Hidden Path Finder',
        'Master Explorer',
        'Sharp Mind',
        'Speed Runner',
        'Strategist',
        'Survivor',
        'Treasure Hunter',
        'Unstoppable',
        'Untouchable',
        'World Savior'
    ]
    achievements: set[str] = set()

    iters = random.randint(4, 14)
    for i in range(iters):
        achievement: str = achievements_list[random.randint(0, 13)]
        while achievement in achievements:
            achievement = achievements_list[random.randint(0, 13)]
        achievements.add(achievement)
        i += 1
    return achievements


def main() -> None:
    print('=== Achievement Tracker System ===\n')
    alice_achieve: set[str] = gen_player_achievement()
    print(f'Player Alice: {alice_achieve}')
    bob_achieve: set[str] = gen_player_achievement()
    print(f'Player Bob: {bob_achieve}')
    charlie_achieve: set[str] = gen_player_achievement()
    print(f'Player Charlie: {charlie_achieve}')
    dylan_achieve: set[str] = gen_player_achievement()
    print(f'Player Dylan: {dylan_achieve}')

    print()

    achievements: set[str] = set.union(
        alice_achieve, bob_achieve, charlie_achieve, dylan_achieve
    )
    print(f'All distinct achievements: {achievements}\n')

    print(f'Common achievements:\
 {dylan_achieve.intersection(alice_achieve, bob_achieve, charlie_achieve)}\n')

    print(f'Only Alice has:\
 {alice_achieve.difference(bob_achieve, charlie_achieve, dylan_achieve)}')
    print(f'Only Bob has:\
 {bob_achieve.difference(alice_achieve, charlie_achieve, dylan_achieve)}')
    print(f'Only Charlie has:\
 {charlie_achieve.difference(bob_achieve, alice_achieve, dylan_achieve)}')
    print(f'Only Dylan has:\
 {dylan_achieve.difference(bob_achieve, charlie_achieve, alice_achieve)}')

    print()

    print(f'Alice is missing: {achievements.difference(alice_achieve)}')
    print(f'Bob is missing: {achievements.difference(bob_achieve)}')
    print(f'Charlie is missing: {achievements.difference(charlie_achieve)}')
    print(f'Dylan is missing: {achievements.difference(dylan_achieve)}')


if __name__ == '__main__':
    main()
