"""Tkinter user profile form with validation and JSON persistence."""

import json
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk

DATA_FILE = Path(__file__).with_name("profile.json")


def validate_profile(name: str, age_text: str) -> dict:
    """Validate inputs before touching storage."""
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Введите имя")
    if not isinstance(age_text, str) or not age_text.isdecimal():
        raise ValueError("Возраст должен быть целым числом от 0 до 130")
    age = int(age_text)
    if not 0 <= age <= 130:
        raise ValueError("Возраст должен быть от 0 до 130")
    return {"name": name.strip(), "age": age}


def save_profile(profile: dict, path: Path | None = None) -> None:
    """Atomically replace the JSON file after successful validation."""
    path = DATA_FILE if path is None else path
    checked = validate_profile(profile["name"], str(profile["age"]))
    temporary = path.with_suffix(".tmp")
    temporary.write_text(
        json.dumps(checked, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    temporary.replace(path)


class ProfileApp:
    """The UI owns widgets; persistence stays independently testable."""

    def __init__(self, root):
        self.root = root
        root.title("Анкета пользователя")
        frame = ttk.Frame(root, padding=20)
        frame.grid(sticky="nsew")
        self.name = tk.StringVar()
        self.age = tk.StringVar()
        self.output = tk.StringVar(value="Добро пожаловать!")
        ttk.Label(frame, textvariable=self.output).grid(
            row=0, column=0, columnspan=2, pady=8
        )
        for row, (label, variable) in enumerate(
            [("Имя", self.name), ("Возраст", self.age)], start=1
        ):
            ttk.Label(frame, text=label).grid(row=row, column=0, sticky="w")
            ttk.Entry(frame, textvariable=variable).grid(row=row, column=1)
        ttk.Button(frame, text="Показать", command=self.show).grid(
            row=3, column=0, pady=8
        )
        ttk.Button(frame, text="Сохранить", command=self.save).grid(
            row=3, column=1, pady=8
        )
        ttk.Button(frame, text="Загрузить", command=self.load).grid(
            row=4, column=0, columnspan=2
        )

    def show(self):
        try:
            profile = validate_profile(self.name.get(), self.age.get())
        except ValueError as error:
            messagebox.showerror("Проверка данных", str(error))
            return
        self.output.set(
            f"Привет, {profile['name']}! Возраст: {profile['age']}"
        )

    def save(self):
        try:
            profile = validate_profile(self.name.get(), self.age.get())
            save_profile(profile)
        except (ValueError, OSError) as error:
            messagebox.showerror("Не удалось сохранить", str(error))
            return
        self.output.set("Данные сохранены")

    def load(self):
        try:
            data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
            if not isinstance(data, dict):
                raise ValueError("Файл должен содержать объект")
            if type(data.get("age")) is not int:
                raise ValueError("Возраст в файле должен быть целым")
            profile = validate_profile(data["name"], str(data["age"]))
        except (OSError, ValueError, KeyError, TypeError) as error:
            messagebox.showerror("Не удалось загрузить", str(error))
            return
        self.name.set(profile["name"])
        self.age.set(str(profile["age"]))
        self.show()


def main():
    root = tk.Tk()
    ProfileApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
