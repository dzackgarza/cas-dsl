"""Older version of the drift fixture."""


def kept(x):
    return x


def changed(old_name):
    return old_name


def removed():
    return 0


class Receiver:
    def method(self):
        return 1
