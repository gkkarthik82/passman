import secrets
import string

def getting_equal_length(num: int) -> list[int]:
    quotient = num // 4
    remainder = num % 4

    result = [quotient] * 4
    for i in range(remainder):
        result[i] += 1
    return result

def generate_secure_password(length: int = 12) -> str:
    if length <= 0:
        raise ValueError("length must be > 0")

    distribution = getting_equal_length(length)

    password_chars: list[str] = []
    password_chars += [secrets.choice(string.ascii_lowercase) for _ in range(distribution[0])]
    password_chars += [secrets.choice(string.ascii_uppercase) for _ in range(distribution[1])]
    password_chars += [secrets.choice(string.digits) for _ in range(distribution[2])]
    password_chars += [secrets.choice(string.punctuation) for _ in range(distribution[3])]

    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)