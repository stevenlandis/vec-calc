from fractions import Fraction
import dataclasses
from typing import Callable


@dataclasses.dataclass(frozen=True)
class VecNode:
    name: str
    val: Fraction

    def __repr__(self) -> str:
        return f"{self.name}({round(self.val, 2)})"

    def __lt__(self, other) -> bool:
        if isinstance(other, VecNode):
            other = other.val
        return self.val < other

    def __gt__(self, other) -> bool:
        if isinstance(other, VecNode):
            other = other.val
        return self.val > other

    def __neg__(self):
        return VecNode(self.name, -self.val)


class Vec:
    def __init__(self, vals: list[tuple[str, Fraction] | VecNode]):
        self._vals = _normalize_vec_list(vals)

    def __repr__(self):
        return f"<{' '.join(str(x) for x in self._vals)}>"

    def __add__(self, other: "Vec") -> "Vec":
        return Vec(_add_items(self._vals, other))

    def __mul__(self, other: int | Fraction) -> "Vec":
        return Vec(_mul_items(self._vals, other))

    def __div__(self, other: int | Fraction):
        other = Fraction(other)
        return Vec([VecNode(val.name, val.val / other) for val in self._vals])

    def __sub__(self, other: "Vec") -> "Vec":
        return self + other * -1

    def scale_to(self, name: str, target: float = 1) -> "Vec":
        target = Fraction(target)
        val_map = {item.name: item.val for item in self._inputs}
        assert name in val_map, f'Unable to find "{name}" in inputs'

        current = val_map[name]
        scale = current / target
        return self * scale

    def __iter__(self):
        return iter(self._vals)

    def __in__(self, name: str):
        return any(val.name == name for val in self._vals)

    def get(self, name: str) -> Fraction:
        for val in self._vals:
            if val.name == name:
                return val.val

        raise KeyError(name)

    def suffix(self, suffix: str | Callable) -> "Vec":
        if callable(suffix):
            return Vec([VecNode(suffix(node.name), node.val) for node in self._vals])

        return Vec([VecNode(node.name + suffix, node.val) for node in self._vals])


def _add_items(left: list[VecNode], right: list[VecNode]) -> list[VecNode]:
    result: list[VecNode] = []
    right_map = {val.name: val.val for val in right}
    for left_val in left:
        right_val = right_map.get(left_val.name)
        if right_val is None:
            result.append(left_val)
        else:
            result.append(VecNode(left_val.name, left_val.val + right_val))
            del right_map[left_val.name]

    for right_name, right_val in right_map.items():
        result.append(VecNode(right_name, right_val))

    return result


def _mul_items(items: list[VecNode], scalar) -> list[VecNode]:
    scalar = Fraction(scalar)
    return [VecNode(item.name, item.val * scalar) for item in items]


def _normalize_vec_list(items: list) -> list[VecNode]:
    result: list[VecNode] = []
    for item in items:
        if isinstance(item, VecNode):
            result.append(item)
        else:
            result.append(VecNode(item[0], Fraction(item[1])))
    return [item for item in result if item.val != 0]
