from typing import Any


def NULL_not_found(object: Any) -> int:
    """Identify and print Python null-like values. Return 0 if found else 1."""
    obj_type = type(object)
    if object is None:
        print(f"Nothing: {object} {obj_type}")
    elif obj_type is float and object != object:
        print(f"Cheese: {object} {obj_type}")
    elif obj_type is int and object == 0:
        print(f"Zero: {object} {obj_type}")
    elif obj_type is str and object == "":
        print(f"Empty: {obj_type}")
    elif obj_type is bool and object is False:
        print(f"Fake: {object} {obj_type}")
    else:
        print("Type not Found")
        return 1
    return 0
