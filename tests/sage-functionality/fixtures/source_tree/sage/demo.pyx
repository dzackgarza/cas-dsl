# cython: language_level=3

def free_function(int value):
    return value + 1


cdef class DemoType:
    cdef int value

    def __init__(self, value):
        self.value = value

    cpdef int method(self, int increment):
        return self.value + increment


cdef class DemoConstructionCategory:
    """A functorial_construction spelling fixture."""
    _functor_category = "DemoCythonConstruction"
