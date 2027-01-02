from ex5 import ft_plant_types


class Plant(ft_plant_types.ft_garden_security.Plant):

    class Statistics:
        def __init__(self) -> None:
            self._grow = 0
            self._age = 0
            self._show = 0

        def add_grow(self) -> None:
            self._grow += 1

        def add_age(self) -> None:
            self._age += 1

        def add_show(self) -> None:
            self._show += 1

        def display(self) -> None:
            print(f"Stats: {self._grow} grow, {self._age} age, "
                  f"{self._show} show")

    def __init__(self, name: str, height: float, age: int) -> None:
        self._stats = self.Statistics()
        super().__init__(name, height, age)

    def grow(self) -> None:
        self._stats.add_grow()
        super().grow()

    def age(self) -> None:
        self._stats.add_age()
        super().age()

    def show(self) -> None:
        self._stats.add_show()
        super().show()

    def show_statistics(self) -> None:
        self._stats.display()

    @staticmethod
    def check_age(age: int) -> bool:
        return age > 365

    @classmethod
    def create_plant(cls) -> "Plant":
        return cls("Unknown plant", 0, 0)


class Flower(ft_plant_types.Flower, Plant):
    pass


class Tree(ft_plant_types.Tree, Plant):

    class TreeStatistics(Plant.Statistics):
        def __init__(self) -> None:
            super().__init__()
            self._shade = 0

        def add_shade(self) -> None:
            self._shade += 1

        def display(self) -> None:
            super().display()
            print(f"{self._shade} shade")

    def __init__(self, name: str, height: float, age: int,
                 trunk_diameter: float) -> None:
        super().__init__(name, height, age, trunk_diameter)
        self._tree_stats = self.TreeStatistics()
        self._stats = self._tree_stats

    def produce_shade(self) -> None:
        self._tree_stats.add_shade()
        super().produce_shade()


class Seed(Flower):
    def __init__(self, name: str, height: float,
                 age: int, color: str) -> None:
        self._seeds = 0
        super().__init__(name, height, age, color)

    def bloom(self) -> None:
        self._seeds = 42
        super().bloom()

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self._seeds}")


def display_statistics(plant: Plant) -> None:
    print(f"[statistics for {plant.name}]")
    plant.show_statistics()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    for days in (30, 400):
        print(f"Is {days} days more than a year? -> "
              f"{Plant.check_age(days)}")

    print("\n=== Flower")
    rose = Flower("Rose", 15, 10, "red")
    rose.show()
    display_statistics(rose)
    rose.grow()
    rose.bloom()
    rose.show()
    display_statistics(rose)

    print("\n=== Tree")
    oak = Tree("Oak", 200, 365, 5)
    oak.show()
    display_statistics(oak)
    oak.produce_shade()
    display_statistics(oak)

    print("\n=== Seed")
    sunflower = Seed("Sunflower", 80, 45, "yellow")
    sunflower.show()
    sunflower.grow()
    sunflower.age()
    sunflower.bloom()
    sunflower.show()
    display_statistics(sunflower)

    print("\n=== Anonymous")
    unknown = Plant.create_plant()
    unknown.show()
    display_statistics(unknown)
