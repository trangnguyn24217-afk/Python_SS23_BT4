import random
import string


def generate_assignment_code():

    chars = string.ascii_uppercase + string.digits

    random_part = "".join(
        random.choices(chars, k=4)
    )

    return f"PY-{random_part}"