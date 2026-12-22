'''
1. Explain why do you get exception in the following example
a = 5
def foo():
    if False:
        a = 7
    print(a)


print(a)
foo()
print(a)

2. Implement custom closure. Inspect how to get access to the variable in closure programmatically (__closure__ attribute).
'''
import inspect
from collections.abc import Callable


def first_task() -> None:
    a = 5
    def foo():
        if False:
            a = 7
        print(a)


    try:
        foo()
    except UnboundLocalError as err:
        print(f"{type(err).__name__}: {err} because Python decides a name's scope at compile time not at runtime")


def make_greeting(name: str, age: int) -> Callable[[], None]:
    def greeting() -> None:
        print(f"Hello, {name}! You are {age}")

    return greeting


def second_task():
    func = make_greeting("Ihor", 7)

    # First variant how to get free vars
    cells = func.__closure__
    names = func.__code__.co_freevars
    for cell, name in zip(cells, names):
        print(f"{name}={cell.cell_contents}")

    # Second variant how to get free vars
    for name, value in inspect.getclosurevars(func).nonlocals.items():
        print(f"{name}={value}")    


def main() -> None:
    first_task()
    second_task()


if __name__ == "__main__":
    main()
