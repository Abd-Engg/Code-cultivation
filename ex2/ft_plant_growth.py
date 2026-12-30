from ex1 import ft_garden_data


class Plant(ft_garden_data.Plant):

    def grow(self) -> None:
        self.height += 0.01*ord(self.name[0])

    def age(self) -> None:
        self.age_days += 1


def PlantCard(Plant: Plant) -> None:
    Plant.show()


def TrackingForWeek(Plant: Plant):
    for i in range(1, 8):
        Plant.grow()
        Plant.age()
        print(f"=== Day {i} ===")
        PlantCard(Plant)
    total = ((0.01*ord(Plant.name[0]))*7)
    print(f"Growth this week:  {total:.2f}cm")


def main() -> None:
    P = Plant("mose", 25, 30)
    print("=== Garden Plant Growth ===")
    # before the week started
    PlantCard(P)
    TrackingForWeek(P)


if __name__ == "__main__":
    main()
