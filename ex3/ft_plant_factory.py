from ex2 import ft_plant_growth


class Plant(ft_plant_growth.Plant):
    def __init__(self, name: str, height: float, age_days: int):
        super().__init__(name, height, age_days)
        self.show()


def main():
    print("Created:  ", end="")
    P1 = Plant("SunFlower", 80, 45)
    print("Created:  ", end="")
    P2 = Plant("Cactus", 5, 120)
    print("Created:  ", end="")
    P3 = Plant("Rose", 25, 30)
    print("Created:  ", end="")
    P4 = Plant("Oka", 200, 365)
    print("Created:  ", end="")
    P5 = Plant("Fern", 15, 120)
    del P1
    del P2
    del P3
    del P4
    del P5


if __name__ == "__main__":
    main()
