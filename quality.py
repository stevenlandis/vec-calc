from recipe import Recipe
from vec import Vec
from fractions import Fraction as Frac
import enum


class Quality(enum.Enum):
    NORMAL = 0
    UNCOMMON = 1
    RARE = 2
    EPIC = 3
    LEGENDARY = 4


_qualities = list(Quality)


def main():
    # r = Frac(1, 40)  # Quality rate
    r = Frac(50, 1000)
    # r = Frac(62, 1000)

    roll_metallic0 = (
        add_quality_odds(
            Recipe(
                [("metallic_astroid", 1)],
                [
                    ("metallic_astroid", Frac(4, 10)),
                    ("carbonic_astroid", Frac(2, 10)),
                    ("oxide_astroid", Frac(2, 10)),
                ],
            ),
            Quality.NORMAL,
            2 * r,
        )
        .reduce()
        .scale_input_to("metallic_astroid", 1)
    )
    roll_carbonic0 = (
        add_quality_odds(
            Recipe(
                [("carbonic_astroid", 1)],
                [
                    ("carbonic_astroid", Frac(4, 10)),
                    ("metallic_astroid", Frac(2, 10)),
                    ("oxide_astroid", Frac(2, 10)),
                ],
            ),
            Quality.NORMAL,
            2 * r,
        )
        .reduce()
        .scale_input_to("carbonic_astroid", 1)
    )
    roll_oxide0 = (
        add_quality_odds(
            Recipe(
                [("oxide_astroid", 1)],
                [
                    ("oxide_astroid", Frac(4, 10)),
                    ("carbonic_astroid", Frac(2, 10)),
                    ("metallic_astroid", Frac(2, 10)),
                ],
            ),
            Quality.NORMAL,
            2 * r,
        )
        .reduce()
        .scale_input_to("oxide_astroid", 1)
    )

    solved_metallic0 = (
        roll_metallic0.cancel_output(
            "carbonic_astroid", (roll_oxide0 + roll_carbonic0).reduce()
        )
        .reduce()
        .scale_input_to("metallic_astroid", 1)
    )

    roll_metallic_uncommon = (
        add_quality_odds(
            Recipe(
                [("metallic_astroid_UNCOMMON", 1)],
                [
                    ("metallic_astroid_UNCOMMON", Frac(4, 10)),
                    ("carbonic_astroid_UNCOMMON", Frac(2, 10)),
                    ("oxide_astroid_UNCOMMON", Frac(2, 10)),
                ],
            ),
            Quality.UNCOMMON,
            2 * r,
        )
        .reduce()
        .scale_input_to("metallic_astroid_UNCOMMON", 1)
    )
    roll_carbonic_uncommon = (
        add_quality_odds(
            Recipe(
                [("carbonic_astroid_UNCOMMON", 1)],
                [
                    ("carbonic_astroid_UNCOMMON", Frac(4, 10)),
                    ("metallic_astroid_UNCOMMON", Frac(2, 10)),
                    ("oxide_astroid_UNCOMMON", Frac(2, 10)),
                ],
            ),
            Quality.UNCOMMON,
            2 * r,
        )
        .reduce()
        .scale_input_to("carbonic_astroid_UNCOMMON", 1)
    )
    roll_oxide_uncommon = (
        add_quality_odds(
            Recipe(
                [("oxide_astroid_UNCOMMON", 1)],
                [
                    ("oxide_astroid_UNCOMMON", Frac(4, 10)),
                    ("metallic_astroid_UNCOMMON", Frac(2, 10)),
                    ("carbonic_astroid_UNCOMMON", Frac(2, 10)),
                ],
            ),
            Quality.UNCOMMON,
            2 * r,
        )
        .reduce()
        .scale_input_to("oxide_astroid_UNCOMMON", 1)
    )

    solved_metallic_uncommon = (
        roll_metallic_uncommon.cancel_output(
            "carbonic_astroid_UNCOMMON",
            (roll_oxide_uncommon + roll_carbonic_uncommon).reduce(),
        )
        .reduce()
        .scale_input_to("metallic_astroid_UNCOMMON", 1)
    )
    solved_carbonic_uncommon = (
        roll_carbonic_uncommon.cancel_output(
            "metallic_astroid_UNCOMMON",
            (roll_metallic_uncommon + roll_oxide_uncommon).reduce(),
        )
        .reduce()
        .scale_input_to("carbonic_astroid_UNCOMMON", 1)
    )
    solved_oxide_uncommon = (
        roll_oxide_uncommon.cancel_output(
            "carbonic_astroid_UNCOMMON",
            (roll_metallic_uncommon + roll_carbonic_uncommon).reduce(),
        )
        .reduce()
        .scale_input_to("oxide_astroid_UNCOMMON", 1)
    )

    roll_metallic_rare = (
        add_quality_odds(
            Recipe(
                [("metallic_astroid_RARE", 1)],
                [
                    ("metallic_astroid_RARE", Frac(4, 10)),
                    ("carbonic_astroid_RARE", Frac(2, 10)),
                    ("oxide_astroid_RARE", Frac(2, 10)),
                ],
            ),
            Quality.RARE,
            2 * r,
        )
        .reduce()
        .scale_input_to("metallic_astroid_RARE", 1)
    )
    roll_carbonic_rare = (
        add_quality_odds(
            Recipe(
                [("carbonic_astroid_RARE", 1)],
                [
                    ("carbonic_astroid_RARE", Frac(4, 10)),
                    ("metallic_astroid_RARE", Frac(2, 10)),
                    ("oxide_astroid_RARE", Frac(2, 10)),
                ],
            ),
            Quality.RARE,
            2 * r,
        )
        .reduce()
        .scale_input_to("carbonic_astroid_RARE", 1)
    )
    roll_oxide_rare = (
        add_quality_odds(
            Recipe(
                [("oxide_astroid_RARE", 1)],
                [
                    ("oxide_astroid_RARE", Frac(4, 10)),
                    ("metallic_astroid_RARE", Frac(2, 10)),
                    ("carbonic_astroid_RARE", Frac(2, 10)),
                ],
            ),
            Quality.RARE,
            2 * r,
        )
        .reduce()
        .scale_input_to("oxide_astroid_RARE", 1)
    )

    solved_metallic_rare = (
        roll_metallic_rare.cancel_output(
            "carbonic_astroid_RARE",
            (roll_oxide_rare + roll_carbonic_rare).reduce(),
        )
        .reduce()
        .scale_input_to("metallic_astroid_RARE", 1)
    )
    solved_carbonic_rare = (
        roll_carbonic_rare.cancel_output(
            "metallic_astroid_RARE",
            (roll_metallic_rare + roll_oxide_rare).reduce(),
        )
        .reduce()
        .scale_input_to("carbonic_astroid_RARE", 1)
    )
    solved_oxide_rare = (
        roll_oxide_rare.cancel_output(
            "carbonic_astroid_RARE",
            (roll_metallic_rare + roll_carbonic_rare).reduce(),
        )
        .reduce()
        .scale_input_to("oxide_astroid_RARE", 1)
    )

    roll_metallic_epic = (
        add_quality_odds(
            Recipe(
                [("metallic_astroid_EPIC", 1)],
                [
                    ("metallic_astroid_EPIC", Frac(4, 10)),
                    ("carbonic_astroid_EPIC", Frac(2, 10)),
                    ("oxide_astroid_EPIC", Frac(2, 10)),
                ],
            ),
            Quality.EPIC,
            2 * r,
        )
        .reduce()
        .scale_input_to("metallic_astroid_EPIC", 1)
    )
    roll_carbonic_epic = (
        add_quality_odds(
            Recipe(
                [("carbonic_astroid_EPIC", 1)],
                [
                    ("carbonic_astroid_EPIC", Frac(4, 10)),
                    ("metallic_astroid_EPIC", Frac(2, 10)),
                    ("oxide_astroid_EPIC", Frac(2, 10)),
                ],
            ),
            Quality.EPIC,
            2 * r,
        )
        .reduce()
        .scale_input_to("carbonic_astroid_EPIC", 1)
    )
    roll_oxide_epic = (
        add_quality_odds(
            Recipe(
                [("oxide_astroid_EPIC", 1)],
                [
                    ("oxide_astroid_EPIC", Frac(4, 10)),
                    ("metallic_astroid_EPIC", Frac(2, 10)),
                    ("carbonic_astroid_EPIC", Frac(2, 10)),
                ],
            ),
            Quality.EPIC,
            2 * r,
        )
        .reduce()
        .scale_input_to("oxide_astroid_EPIC", 1)
    )

    solved_metallic_epic = (
        roll_metallic_epic.cancel_output(
            "carbonic_astroid_EPIC",
            (roll_oxide_epic + roll_carbonic_epic).reduce(),
        )
        .reduce()
        .scale_input_to("metallic_astroid_EPIC", 1)
    )
    solved_carbonic_epic = (
        roll_carbonic_epic.cancel_output(
            "metallic_astroid_EPIC",
            (roll_metallic_epic + roll_oxide_epic).reduce(),
        )
        .reduce()
        .scale_input_to("carbonic_astroid_EPIC", 1)
    )
    solved_oxide_epic = (
        roll_oxide_epic.cancel_output(
            "carbonic_astroid_EPIC",
            (roll_metallic_epic + roll_carbonic_epic).reduce(),
        )
        .reduce()
        .scale_input_to("oxide_astroid_EPIC", 1)
    )

    print(
        solved_metallic0.cancel_output(
            "metallic_astroid_UNCOMMON", solved_metallic_uncommon
        )
        .cancel_output("carbonic_astroid_UNCOMMON", solved_carbonic_uncommon)
        .cancel_output("oxide_astroid_UNCOMMON", solved_oxide_uncommon)
        .cancel_output("metallic_astroid_RARE", solved_metallic_rare)
        .cancel_output("carbonic_astroid_RARE", solved_carbonic_rare)
        .cancel_output("oxide_astroid_RARE", solved_oxide_rare)
        .cancel_output("metallic_astroid_EPIC", solved_metallic_epic)
        .cancel_output("carbonic_astroid_EPIC", solved_carbonic_epic)
        .cancel_output("oxide_astroid_EPIC", solved_oxide_epic)
    )


def add_quality_odds(recipe: Recipe, quality: Quality, quality_rate: Frac) -> Recipe:
    outputs = recipe.outputs
    outputs = Vec(outputs)
    quality_outputs = outputs * quality_rate
    result_outputs = outputs * (1 - quality_rate)

    for next_quality in _qualities[quality.value + 1 :]:
        if next_quality == Quality.LEGENDARY:
            result_outputs += quality_outputs.suffix(
                lambda name: add_quality_suffix(name, next_quality)
            )
        else:
            result_outputs += quality_outputs.suffix(
                lambda name: add_quality_suffix(name, next_quality)
            ) * Frac(9, 10)
            quality_outputs = quality_outputs * Frac(1, 10)

    return Recipe(recipe.inputs, result_outputs)


def add_quality_suffix(name: str, quality: Quality):
    for x in Quality:
        test_suffix = f"_{x.name}"
        if name.endswith(test_suffix):
            name = name[: -len(test_suffix)]
            break

    return f"{name}_{quality.name}"


if __name__ == "__main__":
    main()
