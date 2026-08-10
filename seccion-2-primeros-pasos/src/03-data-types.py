from dataclasses import dataclass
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

# set holds unique values only.
# Python does not include duplicate values in a set.
# unique_integers_collection: set[Literal[1, 2, 3]] = {
unique_integers_collection: set[int] = {
    1,
    2,
    3,
}

# dict holds key-value pairs.
# Literal restricts the keys to specific values.
# Python has no direct equivalent to TypeScript `as const` or `satisfies`.
user_info: dict[Literal["name", "last_name", "age"], str | int] = {
    "name": "Bryan",
    "last_name": "Mendoza",
    "age": 26,
}


# dataclasses are not a data type but are, I believe the same as `zod` schemas
# but these classes are native to the language and DOES NOT perform type checking at runtime
# they leaverage the native primitive types instead of methods like `zod` with
# the difference that they are just a way to get stricter type definitions as the
# object above if you try to access a property, the compiler is not able to
# define a correct type definition based on the property you're trying to acces
# but by using a `dataclass` the compiler is able to do it
@dataclass(frozen=True)
class UserProfile:
    name: str
    last_name: str
    age: int


user_profile: UserProfile = UserProfile(
    age=26,
    # last_name=5, <- Invalid. It will NOT throw at runtime
    last_name="Mendoza",
    name="Bryan",
)


def main() -> None:
    greeting = "Hello"

    name = "Bryan"

    last_name = "Mendoza"

    print(f"{greeting}, {name} {last_name}!")


if __name__ == "__main__":
    main()
