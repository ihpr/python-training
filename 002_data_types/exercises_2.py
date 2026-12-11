"""
1. Implement your own hashable type.
2. Bytes vs strings task: Write a simple program, which reads binary file and shows 10 most common utf8 symbols and their number of occurrences.
3. Bytes vs string task 2: Rewrite previous program to work with 200 GB binary files.
4. Using collections.defaultdict create mapping, which creates default value “Hello” upon accessing non-existent keys
"""
import os
from collections import Counter
from collections import defaultdict


def hashable_type():
    class Point:
        _x: int
        _y: int

        def __init__(self, x: int, y: int) -> None:
            self._x = x
            self._y = y

        @property
        def x(self) -> int:
            return self._x

        @property
        def y(self) -> int:
            return self._y

        def __eq__(self, other: object) -> bool:
            if not isinstance(other, Point):
                raise ValueError("Other object must be a point")
            
            return (self._x, self._y) == (other._x, other._y)

        def __hash__(self) -> int:
            return hash((self._x, self._y))

    p1: Point = Point(1, -1)
    p2: Point = Point(2, 3)
    p3: Point = Point(2, 3)

    print(hash(p1), hash(p2))
    print(p1 == p2)
    print(p2 == p3)

    return


def show_items(items) -> None:
    ITEMS_TO_SHOW = 10

    sorted_items: list = sorted(items, key=lambda item: item[1], reverse=True)
    for symbol, count in sorted_items[:ITEMS_TO_SHOW]:
        print(repr(symbol), count)


def bytes_vs_strings() -> None:
    file_name: str = "example.bin"
    counter: Counter[str] = Counter()

    with open(file_name, "rb") as file:
        data: bytes = file.read()

    text: str = data.decode("utf-8", errors="replace")
    counter.update(text)

    show_items(counter.items())

    return


def bytes_vs_strings_2() -> None:
    CHUNK_SIZE = 1024 ** 2 # 1 MiB

    file_name: str = "example.bin"
    counter: Counter[str] = Counter()

    file_size: int = os.path.getsize(file_name)
    bytes_read: int = 0

    with open(file_name, "rb") as file:
        while chunk := file.read(CHUNK_SIZE):
            counter.update(chunk.decode("utf-8", errors="replace"))

            bytes_read += len(chunk)
            percent = bytes_read / file_size * 100
            print(f"Progress: {percent:.1f}%", end="\r")

    print("\n")
    show_items(counter.items())

    return


def create_hello_dict() -> None:
    hello_dict = defaultdict(lambda: "Hello")
    print(hello_dict["missed"])

    return


def main() -> None:
    print("\n---- Hashable\n")
    hashable_type()
    print("\n---- Bytes 1\n")
    bytes_vs_strings()
    print("\n---- Bytes 2\n")
    bytes_vs_strings_2()
    print("\n---- Hello dict\n")
    create_hello_dict()

    return


if __name__ == "__main__":
    main()
