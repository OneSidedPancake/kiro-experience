"""
fizzbuzz.py
-----------
FizzBuzz implementation.

Given an integer n, counts from 1 to n and prints:
  - "FizzBuzz" if the number is divisible by both 3 and 5
  - "Fizz"     if the number is divisible by 3 only
  - "Buzz"     if the number is divisible by 5 only
  - the number itself if none of the above apply

Usage:
    python fizzbuzz.py
    python fizzbuzz.py --n 15
"""

import argparse


def fizzbuzz(n: int) -> list[str]:
    """
    Generate FizzBuzz output for numbers 1 through n (inclusive).

    Args:
        n (int): The upper bound of the range to evaluate. Must be a positive integer.

    Returns:
        list[str]: A list of strings where each element is either "FizzBuzz",
                   "Fizz", "Buzz", or the string representation of the number.

    Raises:
        ValueError: If n is less than 1.

    Examples:
        >>> fizzbuzz(5)
        ['1', '2', 'Fizz', '4', 'Buzz']
        >>> fizzbuzz(15)[-1]
        'FizzBuzz'
    """
    if n < 1:
        raise ValueError(f"n must be a positive integer, got {n}")

    result = []

    for i in range(1, n + 1):
        # Check divisibility by both 3 and 5 first to avoid partial matches
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            # No divisibility rule matched — use the number itself
            result.append(str(i))

    return result


def main():
    """
    Entry point for the FizzBuzz CLI.

    Parses command-line arguments, runs fizzbuzz(), and prints each
    result on its own line.
    """
    parser = argparse.ArgumentParser(
        description="Print FizzBuzz output from 1 to n."
    )
    parser.add_argument(
        "--n",
        type=int,
        default=15,
        help="Upper bound (inclusive). Must be a positive integer. Default: 15",
    )
    args = parser.parse_args()

    # Run and print results
    for line in fizzbuzz(args.n):
        print(line)


if __name__ == "__main__":
    main()
