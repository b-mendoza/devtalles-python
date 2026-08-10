# PI is a constant value.
PI = 3.1416


def main() -> None:
    # The compiler implicitly infers the type definition of a variable
    greeting = "Hello"

    name = "Bryan"

    last_name = "Mendoza"

    # Private variables
    __greeting = "Hello! I'm learning Python"

    print(f"{greeting}, {name} {last_name}!")

    print(f"The following is the value of a private variable -> {__greeting}")

    print(f"This is the value of π {PI}")


if __name__ == "__main__":
    main()
