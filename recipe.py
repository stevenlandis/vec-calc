from vec import Vec, VecNode
from fractions import Fraction
import dataclasses


@dataclasses.dataclass(frozen=True)
class VecNode:
    name: str
    val: Fraction

    def __repr__(self) -> str:
        return f"{self.name}({float(self.val):.2})"


class Recipe:
    def __init__(
        self, inputs: list[tuple[str, Fraction]], outputs: list[tuple[str, Fraction]]
    ):
        self.inputs = Vec(inputs)
        self.outputs = Vec(outputs)

    def __repr__(self):
        lines: list[str] = []
        for input in sorted(self.inputs, reverse=True):
            lines.append(str(input))
        lines.append("-------------------------")
        for output in sorted(self.outputs, reverse=True):
            lines.append(str(output))
        return "\n".join(lines)

    def __add__(self, other: "Recipe") -> "Recipe":
        return Recipe(
            self.inputs + other.inputs,
            self.outputs + other.outputs,
        )

    def __mul__(self, scalar: int | Fraction) -> "Recipe":
        return Recipe(
            self.inputs * scalar,
            self.outputs * scalar,
        )

    def __div__(self, scalar: int | Fraction):
        return Recipe(
            self.inputs / scalar,
            self.outputs / scalar,
        )

    def __sub__(self, other: "Recipe") -> "Recipe":
        return self + other * -1

    def scale_input_to(self, name: str, target: int | Fraction) -> "Recipe":
        target = Fraction(target)
        current = self.inputs.get(name)
        scale = target / current
        return self * scale

    def scale_output_to(self, name: str, target: int | Fraction) -> "Recipe":
        target = Fraction(target)
        current = self.outputs.get(name)
        scale = target / current
        return self * scale

    def cancel_output(self, name: str, other: "Recipe"):
        this_output = self.outputs.get(name)
        assert this_output is not None

        other_input = other.inputs.get(name)
        assert other_input is not None

        scale = this_output / other_input
        return Recipe(
            self.inputs,
            self.outputs - other.inputs * scale + other.outputs * scale,
        )

    def reduce(self):
        combined = Vec(self.outputs) - Vec(self.inputs)
        return Recipe(
            Vec((-val for val in combined if val < 0)),
            Vec((val for val in combined if val > 0)),
        )
