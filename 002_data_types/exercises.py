"""
1. Create a list with objects of a different type. Sort them by their ids in descending order
2. Using info from the UTF8 table, create bytes object, decoding which you will get '😀' symbol.
3. Make a slice from string ‘123456789’, which returns ‘753’
4. Explain code (do in console):

>>> t = (1,2,3,[5,6,7])
>>> t[3] += [100,200]
>>> print(t)

"""
def sort_list_of_objects() -> list:
    objects = ["str", {"1", "2"}, (3, 4)]
    objects.sort(key=lambda val: id(val), reverse=True)

    return objects


def decode_emoji() -> bytes:
    emoji = "😀"
    emoji_encoded = emoji.encode("utf-8")

    return emoji_encoded


def make_slice() -> str:
    numbers = "123456789"

    return numbers[-3:0:-2]


def main() -> None:
    print(sort_list_of_objects())
    print(decode_emoji())
    print(make_slice())

    return

if __name__ == "__main__":
    main()
