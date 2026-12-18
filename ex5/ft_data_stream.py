#!/usr/bin/env python3

from typing import Generator
import random


def gen_event(events_number: int) -> Generator[tuple[str, str]]:
    names = ['alice', 'bob', 'charlie', 'dylan']
    actions = ['climb', 'eat', 'grab', 'move', 'release', 'run', 'sleep']
    n: int = 0
    while n < events_number:
        names_idx: int = random.randint(0, len(names) - 1)
        actions_idx: int = random.randint(0, len(actions) - 1)
        yield (names[names_idx], actions[actions_idx])
        n += 1


def main() -> None:
    print('=== Game Data Stream Processor ===')

    event_generator: Generator[tuple[str, str]] = gen_event(1000)
    for i in range(1000):
        event: tuple[str, str] = next(event_generator)
        print(f'Event {i}: Player {event[0]} did action {event[1]}')

    event_generator = gen_event(10)
    event_list: list[tuple[str, str]] = []
    for i in range(10):
        event_list.append(next(event_generator))
    print(f'Built list of 10 events: {event_list}')

    while len(event_list) > 0:
        print(f'Got event from list: {event_list.pop()}')
        print(f'Remains in list: {event_list}')


if __name__ == '__main__':
    main()
