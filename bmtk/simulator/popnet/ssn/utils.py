from functools import wraps


def empty_decorator(func):
    @wraps(func)
    pass
