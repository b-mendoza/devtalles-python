from typing import Literal

# Examples of data types.
# Strings (str) -> basically, text
user_name: str = "Bryan"
greeting: str = "Hello"

# Integers (int) -> numbers without decimals
total_count: int = 2_000
user_age: int = 26
cat_population: int = 1

# Floats (float) -> numbers with decimal
price: float = 20.42
temperature: float = 27.3

# Booleans (bool) -> true- or false-like values
is_active: bool = True
is_account_verified: bool = False
is_studying: bool = True

# Lists of elements (list[<primitive-data-type>])
numeric_values: list[int] = [1, 2, 3]
text_entries: list[str] = ["a", "b", "c"]

# Tuples ->
predefined_choices: tuple[
    Literal["day"], Literal["green"], Literal["happy"], Literal[5]
] = ("day", "green", "happy", 5)


def main() -> None:
    greeting = "Hello"

    name = "Bryan"

    last_name = "Mendoza"

    print(f"{greeting}, {name} {last_name}!")


if __name__ == "__main__":
    main()
