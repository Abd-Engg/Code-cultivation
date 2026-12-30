class Plant():
    def __init__(self, name: str = "", height: float = 0,
                 age_days: int = 0) -> None:
        self.name = name.capitalize()
        if height < 0:
            print("Error, height can't be negative")
            self._height = 0.0
        else:
            self._height = height
        if age_days < 0:
            print("Error, age can't be negative")
            self._age = 0
        else:
            self._age = age_days
        self.show()

    def set_height(self, height: float) -> None:
        if (height < 0):
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {self._height}cm")

    def set_age(self, age: int) -> None:
        if (age < 0):
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = age
            print("Age updated:  ", self._age, "days")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def grow(self) -> None:
        self._height += 0.01*ord(self.name[0])

    def age(self) -> None:
        self.age_days += 1

    def show(self):
        print(f"{self.name}:  {self._height:.1f}cm,\
 {self._age} days old")


if __name__ == "__main__":
    print("=== Garden Security System ===")
    print("Plant Created:  ", end="")
    plant = Plant("rose", 15.0, 10)

    print()

    plant.set_height(25)
    plant.set_age(30)

    print()

    plant.set_height(-5)
    plant.set_age(-10)

    print()

    print("Current state:  ", end="")
    plant.show()
