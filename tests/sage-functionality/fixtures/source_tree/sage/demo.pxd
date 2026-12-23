cdef class DemoDeclared:
    cdef int value

    cpdef int declared_method(self, int value)
