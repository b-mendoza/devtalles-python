# Constants
PI = 3.1416


def main() -> None:
    # The compiler implicitly infers the type definition of a variable
    greeting = "Hello"

    name = "Bryan"

    last_name = "Mendoza"

    # Private variables
    __greeting = "Hello! I'm learning Python"

    print(f"{greeting}, {name} {last_name}!")


if __name__ == "__main__":
    main()
