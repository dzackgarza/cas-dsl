"""Source fixture for Sage functionality inventory checks."""


def rank(x):
    return len(x)


class FreeModule_generic:
    def __init__(self, rank):
        self._rank = rank

    def rank(self):
        return self._rank

    alias = rank


class Collision:
    def collide(self):
        return 0

    def collide(self, value):
        return value


class Enumeration:
    def rank(self, value):
        return 0 if value is not None else None

    def unrank(self, index):
        return index


class FunctorialConstructionCategory:
    pass


class DemoConstruction(FunctorialConstructionCategory):
    """A functorial_construction spelling fixture."""

    _functor_category = "DemoConstruction"


class DemoDocumentedConstruction:
    """A functorial construction spelling fixture."""
