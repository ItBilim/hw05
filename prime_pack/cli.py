import click
from .core import pipeline


@click.command()
@click.option("--count", default=13000, help="Number of primes")
@click.option("--seed", default=100, help="Random seed")
def main(count, seed):
    result = pipeline(count=count, seed=seed)
    print(result)


if __name__ == "__main__":
    main()