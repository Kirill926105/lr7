class RectCorrectError(ValueError):
    pass

from .collision_module import (
    isCorrectRect,
    isCollisionRect,
    intersectionAreaRect,
    intersectionAreaMultiRect
)