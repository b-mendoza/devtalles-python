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


# A dataclass is not a data type.
# A dataclass is similar to a Zod schema in TypeScript.
# Dataclasses are part of Python.
# A dataclass does not check types at runtime.
# A dataclass uses native types for each field.
# Zod uses methods to define and validate types.
# For a dict, the type checker cannot infer the type of each key.
# For a dataclass, the type checker can infer the type of each field.
@dataclass(frozen=True)
class UserProfile:
    name: str
    last_name: str
    age: int


user_profile: UserProfile = UserProfile(
    age=26,
    # last_name=5 is not valid. Python does not raise an error at runtime.
    last_name="Mendoza",
    name="Bryan",
)


def main() -> None:
    greeting = "Hello"

    print(f"{greeting}, {user_profile.name} {user_profile.last_name}!")


if __name__ == "__main__":
    main()
