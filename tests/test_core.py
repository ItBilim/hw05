from prime_pack.core import is_prime, generate_primes, compute_checksum, pipeline

def test_is_prime():
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(4) is False
    assert is_prime(1) is False


def test_generate_primes():
    primes = generate_primes(5)
    assert primes == [2, 3, 5, 7, 11]


def test_checksum():
    nums = [1, 2, 3]
    result = compute_checksum(nums)
    assert isinstance(result, int)


def test_pipeline_deterministic():
    result1 = pipeline(10, seed=100)
    result2 = pipeline(10, seed=100)
    assert result1 == result2