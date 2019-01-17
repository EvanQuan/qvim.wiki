# Partial applications in Python
# Can't use operator sections

from functools import partial


def plus(x, y):
    return x + y


def mod(x, y):
    return x % y


def compose(f, g):
    return lambda x: f(g(x))


def caesar(message: str, amount: int) -> str:
    lst = list(map(chr,
                   map(partial(mod, y=128),
                       map(partial(plus, amount),
                           map(ord, message)))))
    s = "".join(lst)
    return s


print(caesar("Hello, World!", 3))


def caesar2(message: str, amount: int) -> str:
    efunc = compose(chr,
                    compose(partial(mod, y=128),
                            compose(partial(plus, amount), ord)))
    lst = list(map(efunc, message))
    s = "".join(lst)
    return s


print(caesar2("Hello, World!", 3))
