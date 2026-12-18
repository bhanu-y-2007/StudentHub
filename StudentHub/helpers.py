def validate_name(name):
    return bool(name.strip())


def validate_age(age):
    return 1 <= age <= 120


def validate_marks(marks):
    return 0 <= marks <= 100