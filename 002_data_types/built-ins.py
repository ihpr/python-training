import asyncio


def __abs_usage() -> None:
    print("\n----- abs()\n")

    print(abs(-1))

    return


async def __aiter_usage() -> None:
    print("\n----- aiter()\n")

    async def __gen():
        yield 1
        yield 2


    it = aiter(__gen())
    print(await anext(it), await anext(it))

    return


def __all_usage() -> None:
    print("\n----- all()\n")

    print(all([True, True]))

    return


def __any_usage() -> None:
    print("\n----- any()\n")

    print(any([False, False]))
    print(any([True, False, False]))

    return


def __ascii_usage() -> None:
    print("\n----- ascii()\n")

    print(ascii("naïve 🐍"))

    return


def __bin_usage() -> None:
    print("\n----- bin()\n")

    print(bin(1))

    return


def __bool_usage() -> None:
    print("\n----- bool()\n")

    print(bool(1))

    return


def __breakpoint_usage() -> None:
    print("\n----- breakpoint()\n")

    print("Use n - next, c - continue to the enxt breakpoint, q - to quit")
    breakpoint()

    return


def __bytearray_byte_usage() -> None:
    print("\n----- bytearray() and bytes()\n")

    greeting = bytearray(b"hello")
    CAPITAL_H = 0x48
    greeting[0] = CAPITAL_H
    print(greeting)
    print(bytes(greeting))

    return


def __callable_usage() -> None:
    print("\n----- callable()\n")

    print(callable(callable))
    print(callable(1))

    return


def __chr_usage() -> None:
    print("\n----- chr()\n")

    print(chr(8364))

    return


def __classmethod_usage() -> None:
    print("\n----- classmethod()\n")


    class Foo:
        @classmethod
        def bar(cls) -> None:
            print("bar")

            return


    Foo().bar()


def __compile_and_eval_usage() -> None:
    print("\n----- compile() and eval()\n")

    source: str = "print('Hello, world!')"
    code = compile(source, filename="<string>", mode="eval")

    eval(code)

    return


def __complex_usage() -> None:
    print("\n----- complex()\n")

    num = complex('1+3j')
    print(num)

    return


def __delattr_and_hasattr_usage() -> None:
    print("\n----- delattr() and hasattr()\n")


    class Foo:
        bar: str = 'bar'


    print("Before delete:", hasattr(Foo, 'bar'))
    delattr(Foo, 'bar') # del foo.bar
    print("After delete:", hasattr(Foo, 'bar'))

    return


def __dict_usage() -> None:
    print("\n----- dict()\n")

    print(dict(foo=100, bar=200))
    print(dict([('foo', 100), ('bar', 200)]))
    print({'foo': 100, 'bar': 200})

    return


def __dir_usage() -> None:
    print("\n----- dir()\n")


    class Foo:
        bar: str = "bar"


    f = Foo
    print(dir(f))

    return


def __divmod_usage() -> None:
    print("\n----- divmod()\n")

    print(divmod(10, 2))

    return


def __enumerate_usage() -> None:
    print("\n----- enumerate()\n")

    print(list(enumerate([1,2,3,4])))

    return


def __exec_usage() -> None:
    print("\n----- exec()\n")

    exec("print('Code from exec')")

    return


def __filter_usage() -> None:
    print("\n----- filter()\n")

    l = [a for a in range(10)]
    print(list(filter(lambda x: x % 2 == 0, l)))

    return


def __float_usage() -> None:
    print("\n----- float()\n")

    print(float(0))
    print(float(True))
    print(float("420.12"))

    return


def __format_usage() -> None:
    print("\n----- format()\n")

    print(format(7, "+d"))

    return


def __frozendict_usage() -> None:
    print("\n----- frozendict()\n")

    fd = frozendict(key=10, value=100)
    print(fd)

    return


def __frozenset_usage() -> None:
    print("\n----- frozenset()\n")

    fs = frozenset([1, 2, 3])
    print(fs)

    return


def __getattr_usage() -> None:
    print("\n----- getattr()\n")


    class Foo:
        bar: str = "bar!"


    print(getattr(Foo, 'bar'))

    return


def __globals_usage() -> None:
    print("\n----- globals()\n")

    print(globals())

    return


def __hash_usage() -> None:
    print("\n----- hash()\n")

    print(hash("srting"))

    return


def __help_usage() -> None:
    print("\n----- help()\n")

    print(help())

    return


def __hex_usage() -> None:
    print("\n----- hex()\n")

    print(hex(1))

    return


def __id_usage() -> None:
    print("\n----- id()\n")

    print(id("string"))

    return


def __input_usage() -> None:
    print("\n----- input()\n")

    i = input("How is it going?\n")
    print(f"Your input is {i}!")

    return


def __int_usage() -> None:
    print("\n----- int()\n")

    print(int(1.0))
    print(int(False))
    print(int("420"))

    return


def __isinstance_usage() -> None:
    print("\n----- isinstance()\n")


    class Foo:
        pass


    print(isinstance(1, int))
    print(isinstance(frozenset([1, 2, 3]), set))
    print(isinstance(Foo(), Foo))
    print(isinstance("", Foo))

    return


def __issubclass_and_type_usage() -> None:
    print("\n----- issubclass() and type()\n")


    class Foo:
        pass


    print(issubclass(type(1.0), int))
    print(issubclass(frozenset, set))
    print(issubclass(frozendict, dict))
    print(issubclass(Foo, Foo))
    print(issubclass(bool, int))

    return


def __iter_and_next_usage() -> None:
    print("\n----- iter() and next()\n")

    i = iter("string")
    print(next(i))
    print(next(i))

    return


def __len_usage() -> None:
    print("\n----- len()\n")

    print(len([1,2,3,4]))

    return


def __list_usage() -> None:
    print("\n----- list()\n")

    print(list())
    print(list([1, 2, 3]))
    print([1, 2, 3])
    print(list((1, 2)))
    print(list(dict(k=1, v=2)))
    print(list({"k": 1, "v": 2}))
    print(list("string"))

    return


def __locals_usage() -> None:
    print("\n----- locals()\n")

    print(locals())
    _ = 10
    print(locals())

    return


def __map_usage() -> None:
    print("\n----- map()\n")

    print(list(map(lambda x: x + 2, [1, 2, 3])))

    return


def __max_usage() -> None:
    print("\n----- max()\n")

    print(max([1, 2, 3, 3, 2]))
    print(max(["apple", "banana", "cacao", "cherry", "cantaloupe", "avocado"]))
    print(max([[1, 2, 3], [1, 2]]))

    return


def __memoryview_usage() -> None:
    print("\n----- memoryview()\n")

    view = memoryview(b"string")
    print(view.readonly)
    print(view.tolist())

    return


def __min_usage() -> None:
    print("\n----- min()\n")

    print(min([1, 2, 3, 3, 2]))
    print(min(["apple", "banana", "cacao", "cherry", "cantaloupe", "avocado"]))
    print(min([[1, 2, 3], [1, 2]]))

    return


def __object_usage() -> None:
    print("\n----- object()\n")

    print(object())

    return


def __oct_usage() -> None:
    print("\n----- oct()\n")

    print(oct(10))

    return


def __open_usage() -> None:
    print("\n----- open()\n")

    filePath = "example.txt"
    encoding = "utf-8"

    with open(file=filePath, mode="w", encoding=encoding) as file:
        file.write("Nothing here!")

    with open(file=filePath, mode="r", encoding=encoding) as file:
        text: str = file.read()

    print("From file: ", text)

    return


def __ord_usage() -> None:
    print("\n----- ord()\n")

    print(ord("L"))

    return


def __pow_usage() -> None:
    print("\n----- pow()\n")

    print(pow(4, 20))

    return


def __property_and_setter_and_deleter_usage() -> None:
    print("\n----- @property and @setter and @deleter \n")


    class Foo:
        DEF = "default"
        DEL = "DELETED"

        def __init__(self, bar: str = DEF) -> None:
            self._bar = bar

        @property
        def bar(self) -> str:
            return self._bar

        @bar.setter
        def bar(self, value: str) -> None:
            self._bar = value

        @bar.deleter
        def bar(self):
            self._bar = self.DEL


    foo = Foo()
    print(foo.bar)
    foo.bar = "Bar!"
    print(foo.bar)
    del foo.bar
    print(foo.bar)

    return


def __range_usage() -> None:
    print("\n----- range()\n")

    for i in range(0, 5):
        print(i)

    return


def __repr_usage() -> None:
    print("\n----- repr()\n")


    class User:
        def __init__(self, f_name: str, l_name: str):
            self.f_name = f_name
            self.l_name = l_name

        def __repr__(self) -> str:
            return f"{self.f_name} {self.l_name}"
        

    usr = User("John", "Doe")
    print(repr(usr))

    return


def __reversed_usage() -> None:
    print("\n----- reversed()\n")

    lst = [1,2,3,4,5]
    rev = reversed(lst)

    for val in rev:
        print(val)

    return


def __round_usage() -> None:
    print("\n----- round()\n")

    print(round(10.512, 2))

    return


def __set_usage() -> None:
    print("\n----- set()\n")

    print(set())
    print(set([1, 2]))
    print(set({3, 4}))

    return


def __setattr_usage() -> None:
    print("\n----- setattr()\n")


    class Foo:
        pass


    foo = Foo()
    setattr(foo, "bar", "Bar!!!")
    print(foo.bar)

    return


def __sentinel_usage() -> None:
    print("\n----- sentinel()\n")

    MISSING = sentinel("MISSING", repr="<MISSING>")
    print(MISSING)

    return


def __slice_usage() -> None:
    print("\n----- slice()\n")

    s = slice(0, 2)
    lst = [1, 2, 3, 4, 5]
    print(lst[s])
    print(lst[:2])

    return


def __sorted_usage() -> None:
    print("\n----- sorted()\n")

    lst = [4, 2, 5, 1, 3]
    print(sorted(lst))

    dct = {"c": 5, "a": 4, "b": 6}
    print(sorted(dct))

    return


def __staticmethod_usage() -> None:
    print("\n----- @staticmethod\n")


    def anotherone_regular_function() -> str:
        return "Another one!"
    

    class Foo:
        anotherone = staticmethod(anotherone_regular_function)

        @staticmethod
        def one_regular_function() -> str:
            return "The one!"
        

    print(Foo.one_regular_function())
    print(Foo.anotherone())

    return


def __str_usage() -> None:
    print("\n----- str()\n")

    print(str(False))
    print(str(1))
    print(str(1.0))
    print(str(complex("2+5j")))

    return


def __sum_usage() -> None:
    print("\n----- sum()\n")

    print(sum([1,2,3,4,5]))

    return


def __super_usage() -> None:
    print("\n----- super()\n")


    class Bar:
        def mthd(self) -> str:
            return "Bar"


    class Foo(Bar):
        def mthd(self):
            return super().mthd()
        

    foo  = Foo()
    print(foo.mthd())

    return


def __tuple_usage() -> None:
    print("\n----- tuple()\n")

    print(tuple([1, 2]))

    return


def __zip_usage() -> None:
    print("\n----- zip()\n")

    fruits = ["apple", "pear", "cherry"]
    grams = [100, 200, 300]

    for position in zip(fruits, grams):
        print(position)

    return


def __vars_usage() -> None:
    print("\n----- vars()\n")

    _ = 1
    __ = 2

    print(vars())

    return


def __main() -> None:
    __abs_usage()
    asyncio.run(__aiter_usage())
    __all_usage()
    __any_usage()
    __ascii_usage()
    __bin_usage()
    __bool_usage()
    __breakpoint_usage()
    __bytearray_byte_usage()
    __callable_usage()
    __chr_usage()
    __classmethod_usage()
    __compile_and_eval_usage()
    __complex_usage()
    __delattr_and_hasattr_usage()
    __dict_usage()
    __dir_usage()
    __divmod_usage()
    __enumerate_usage()
    __exec_usage()
    __filter_usage()
    __float_usage()
    __format_usage()
    __frozendict_usage()
    __frozenset_usage()
    __getattr_usage()
    __globals_usage()
    __hash_usage()
    __help_usage()
    __hex_usage()
    __id_usage()
    __input_usage()
    __int_usage()
    __isinstance_usage()
    __issubclass_and_type_usage()
    __iter_and_next_usage()
    __len_usage()
    __list_usage()
    __locals_usage()
    __map_usage()
    __max_usage()
    __memoryview_usage()
    __min_usage()
    __object_usage()
    __oct_usage()
    __open_usage()
    __ord_usage()
    __pow_usage()
    __property_and_setter_and_deleter_usage()
    __range_usage()
    __repr_usage()
    __reversed_usage()
    __round_usage()
    __set_usage()
    __setattr_usage()
    __sentinel_usage()
    __slice_usage()
    __sorted_usage()
    __staticmethod_usage()
    __str_usage()
    __sum_usage()
    __super_usage()
    __tuple_usage()
    __vars_usage()
    __zip_usage()

    return
    

if __name__ == "__main__":
    __main()
