#!/usr/bin/env python3

import sys


def fill_inventory(item_list: list[str] | None = None) -> dict[str, int]:
    inventory: dict[str, int] = dict()
    if isinstance(item_list, list):
        for item in item_list:
            if isinstance(item, str):
                if ':' not in item:
                    print(f'Error - invalid parameter \'{item}\'')
                    continue
                [key, value] = item.split(':')
                if key in inventory.keys():
                    print(f'Redundant item \'{key}\' - discarding')
                    continue
                try:
                    value_int: int = int(value)
                except ValueError:
                    print(f'Quantity error for \'{key}\':\
 invalid literal for int() with base 10: \'{value}\'')
                    continue
                inventory.update({key: value_int})
    return inventory


def main() -> None:
    print('=== Inventory System Analysis ===')
    if len(sys.argv) > 1:
        inventory: dict[str, int] = fill_inventory(sys.argv[1:])
        print(f'Got inventory: {inventory}')
        print(f'Item list: {inventory.keys()}')
        print(f'Total quantity of the {len(inventory.keys())} items:\
 {sum(inventory.values())}')

        for item in inventory.keys():
            print(f'Item {item} represents\
 {round((inventory[item] / sum(inventory.values()) * 100), 1)}%')

        least_abundant: str = ''
        most_abundant: str = ''
        for item in inventory.keys():
            if inventory[item] == min(inventory.values()):
                least_abundant = item
            elif inventory[item] == max(inventory.values()):
                most_abundant = item
        print(f'Item most abundant: {most_abundant}\
 with quantity {inventory[most_abundant]}')
        print(f'Item least abundant: {least_abundant}\
 with quantity {inventory[least_abundant]}')

        inventory.update({'magic_item': 1})
        print(f'Updated inventory: {inventory}')


if __name__ == '__main__':
    main()
