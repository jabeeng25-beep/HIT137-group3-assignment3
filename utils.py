# utils.py
import functools
import time

def log_decorator(func):
    """Simple decorator for logging function calls."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[LOG] Calling {func.__name__}")
        result = func(*args, **kwargs)
        print(f"[LOG] {func.__name__} finished")
        return result
    return wrapper


def timeit_decorator(func):
    """Simple timing decorator."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        t0 = time.time()
        result = func(*args, **kwargs)
        print(f"[TIME] {func.__name__} took {time.time()-t0:.3f}s")
        return result
    return wrapper


def validate_input(func):
    """Decorator for input validation (example)."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        if len(args) > 1 and args[1] in (None, ""):
            return "Error: empty input"
        return func(*args, **kwargs)
    return wrapper
