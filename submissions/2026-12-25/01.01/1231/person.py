"""A minimal documented Person class."""


class Person:
    """Store a person's name and age and print descriptive messages."""

    def __init__(self, name: str, age: int):
        # Check the invariant once at creation.
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Имя должно быть непустой строкой")
        if isinstance(age, bool) or not isinstance(age, int) or age < 0:
            raise ValueError("Возраст должен быть неотрицательным целым")
        self.name = name.strip()
        self.age = age

    def greet(self) -> None:
        """Print the greeting required by the assignment."""
        print(f"Привет, {self.name}!")

    def get_info(self) -> None:
        """Print both attributes in the specified format."""
        print(f"Имя: {self.name}, Возраст: {self.age}")


if __name__ == "__main__":
    person = Person("Ильмир", 18)
    person.greet()
    person.get_info()
