class Plant:
    def __init__(self, name: str, height: float, age_days: int) -> None:
        self.name = name
        self.height = height
        self.age_days = age_days

    def show(self) -> None:
        print(f"{self.name}:  {self.height:.1f}cm, {self.age_days} days old")


def main() -> None:
    Rose = Plant("Rose", 25, 30)
    SunFlower = Plant("SunFlower", 80, 45)
    Cactus = Plant("Cactus", 15, 120)
    print("")
    Rose.show()
    SunFlower.show()
    Cactus.show()


if __name__ == "__main__":
    main()
