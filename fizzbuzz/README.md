# FizzBuzz

Count from 1 to `n` and print:

| Condition              | Output       |
|------------------------|--------------|
| Divisible by 3 and 5   | `FizzBuzz`   |
| Divisible by 3 only    | `Fizz`       |
| Divisible by 5 only    | `Buzz`       |
| None of the above      | the number   |

## Usage

```bash
# Default (n = 15)
python fizzbuzz.py

# Custom value
python fizzbuzz.py --n 5
```

## Examples

```
$ python fizzbuzz.py --n 5
1
2
Fizz
4
Buzz
```

```
$ python fizzbuzz.py --n 15
1
2
Fizz
4
Buzz
Fizz
7
8
Fizz
Buzz
11
Fizz
13
14
FizzBuzz
```

## Project structure

```
fizzbuzz/
├── fizzbuzz.py   # Core logic + CLI entry point
└── README.md     # This file
```
