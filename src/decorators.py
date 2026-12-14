import logging
from functools import wraps


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def monitor_calls(max_calls: int):

    if max_calls <= 0:
        raise ValueError("max_calls must be greater than zero")

    def decorator(func):
        calls = 0

        @wraps(func)
        def wrapper(*args, **kwargs):
            nonlocal calls

            if calls >= max_calls:
                logging.warning(
                    "Function %s exceeded call limit",
                    func.__name__
                )
                raise RuntimeError("Maximum number of calls exceeded")

            calls += 1

            logging.info(
                "Calling %s (%s/%s)",
                func.__name__,
                calls,
                max_calls
            )

            return func(*args, **kwargs)

        return wrapper

    return decorator


def log_execution(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        logging.info("Started %s", func.__name__)

        try:
            result = func(*args, **kwargs)
        except Exception:
            logging.exception("Error in %s", func.__name__)
            raise

        logging.info("Finished %s", func.__name__)
        return result

    return wrapper
