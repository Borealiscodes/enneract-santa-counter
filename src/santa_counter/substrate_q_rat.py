from fractions import Fraction

def collapse_substrate(channels: tuple[Fraction, ...], cube: tuple[Fraction, ...]) -> list[list[Fraction]]:
    assert len(channels) == 5 and len(cube) == 9
    cell_value = sum(channels, Fraction(0)) + sum(cube, Fraction(0))
    return [[cell_value]]
