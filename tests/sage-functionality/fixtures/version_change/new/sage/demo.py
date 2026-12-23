"""Newer version of the drift fixture."""


def kept(x):
    return x


def changed(new_name):
    return new_name


def added(value):
    return value


class Receiver:
    def method(self, extra):
        return extra
