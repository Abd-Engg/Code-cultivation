from ex4 import ft_garden_security


# Declaring  three classes with different types [Flower,Tree,Vegetable]
# Each one is derived class from the base class Plant
class Flower (ft_garden_security.Plant):
    def __init__(F, name: str, height: float, age: int,  color: str) -> None:
        F.color = color
        super().__init__(name, height, age)
        print(f"{F.name} has not bloomed yet")

    def show(F):
        super().show()
        print(f"Color: {F.color}")

    def bloom(F):
        F.show()
        print(f"{F.name} is blooming beautifully!")

###


class Tree (ft_garden_security.Plant):
    def __init__(T, name: str, height: float,
                 age: int, trunk_diameter: str) -> None:
        T.trunk_diameter = trunk_diameter
        super().__init__(name, height, age)

    def show(T) -> None:
        super().show()
        print(f"Trunk diameter: {T.trunk_diameter}cm")

    def produce_shade(T):
        print(f"Tree {T.name} now produces a shade of \
              {T._height}cm long and {T.trunk_diameter}cm wide.")

###


class Vegetable (ft_garden_security.Plant):
    def __init__(V, name: str,
                 height: float, age: int, harvest_season: str) -> None:
        V.harvest_season = harvest_season
        V.nutritional_value = 0
        super().__init__(name, height, age)

    def grow(V, days: int) -> None:
        for D in range(days):
            super().grow()
        V.nutritional_value += days

    def inc_age(V, days: int) -> None:
        sum = V._age + days
        V.set_age(sum)

    def show(V) -> None:
        super().show()
        print("Harvest season:", V.harvest_season)
        print("Nutritional value:", V.nutritional_value)


def main():
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("Rose", 15, 10, "red")
    print("[asking the rose to bloom]")
    rose.bloom()

    print("\n=== Tree")
    oak = Tree("Oak", 200, 365, 5)
    print("[asking the oak to produce shade]")
    oak.produce_shade()

    print("\n=== Vegetable")
    tomato = Vegetable("Tomato", 5, 10, "April")
    print("[make tomato grow and age for 20 days]")
    tomato.grow(20)
    tomato.show()


if __name__ == "__main__":
    main()
