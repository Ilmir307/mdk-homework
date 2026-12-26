"""Простой класс с атрибутами экземпляра и двумя методами вывода."""


class Person:
    """Хранит имя и возраст человека и печатает сведения о нём."""

    def __init__(self, name: str, age: int):
        """Проверяет данные и создаёт независимые атрибуты экземпляра."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Имя должно быть непустой строкой")
        # bool — подтип int, но не является допустимым возрастом.
        if isinstance(age, bool) or not isinstance(age, int) or age < 0:
            raise ValueError("Возраст должен быть неотрицательным целым")
        self.name = name.strip()
        self.age = age

    def greet(self) -> None:
        """Выводит приветствие в формате, заданном в условии."""
        print(f"Привет, {self.name}!")

    def get_info(self) -> None:
        """Выводит оба атрибута; метод печатает, а не возвращает строку."""
        print(f"Имя: {self.name}, Возраст: {self.age}")


if __name__ == "__main__":
    # Создаём объект, затем вызываем оба метода этого экземпляра.
    person = Person("Ильмир", 18)
    person.greet()
    person.get_info()
