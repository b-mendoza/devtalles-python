from typing import Literal

# Examples of data types.
# str holds text.
user_name: str = "Bryan"
greeting: str = "Hello"

# int holds whole numbers.
total_count: int = 2_000
user_age: int = 26
cat_population: int = 1

# float holds numbers with a decimal part.
price: float = 20.42
temperature: float = 27.3

# bool holds True or False.
is_active: bool = True
is_account_verified: bool = False
is_studying: bool = True

# list holds an ordered group of values.
numeric_values: list[int] = [1, 2, 3]
text_entries: list[str] = ["a", "b", "c"]

# tuple holds ordered values that you cannot change.
predefined_choices: tuple[
    Literal["day"], Literal["green"], Literal["happy"], Literal[5]
] = ("day", "green", "happy", 5)

# sets -> they can hold only unique references of a value, duplicates are excluded/filtered out
# unique_integers_collection: set[Literal[1, 2, 3]] = {
unique_integers_collection: set[int] = {
    1,
    2,
    3,
}

# dictionaries -> key value pairs like an object
# I'm not sure if Python has their own `as const` or `satisfies` counterparts to
# leaverage the compiler's capability of implicity inferring the type of a value
user_info: dict[Literal["name", "last_name", "age"], str | int] = {
    "name": "Bryan",
    "last_name": "Mendoza",
    "age": 26,
}


def main() -> None:
    greeting = "Hello"

    name = "Bryan"

    last_name = "Mendoza"

    print(f"{greeting}, {name} {last_name}!")


if __name__ == "__main__":
    main()
