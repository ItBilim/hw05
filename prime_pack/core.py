import random

MOD = 1_000_000_007


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2

    return True


def generate_primes(count: int):
    primes = []
    num = 2

    while len(primes) < count:
        if is_prime(num):
            primes.append(num)
        num += 1

    return primes


def compute_checksum(numbers):
    checksum = 0
    for x in numbers:
        checksum = (checksum + x) ** 2 % MOD
    return checksum


def pipeline(count=13000, seed=100):
    primes = generate_primes(count)
    random.seed(seed)
    random.shuffle(primes)
    return compute_checksum(primes)