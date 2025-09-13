from recipe import Recipe
from vec import Vec
from fractions import Fraction as Frac
import enum


def main():
    recycler = Recipe(
        [("recycler", 1)],
        [
            ("steel", 20),
            ("gear", 40),
            ("blue-circuit", 6),
            ("concrete", 20),
        ],
    )

    print(recycler * 80)


if __name__ == "__main__":
    main()
