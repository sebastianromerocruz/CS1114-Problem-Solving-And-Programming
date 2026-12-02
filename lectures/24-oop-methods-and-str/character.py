from weapon import Weapon


class Character:
    def __init__(self, name, weapon, health, attack, defense):
        self.name = name
        self.weapon = weapon
        self.health = health
        self.attack = attack
        self.defense = defense

    def get_health(self):
        print(f"{self.name} has {self.health}pp remaining.")

    def attack_enemy(self):
        return self.attack + self.weapon.get_power_boost()


def main():
    weapon = Weapon("Master Sword", 42)
    protag = Character("Link", weapon, 100, 50, 50)

    print(f"{protag.name} attacks enemy with {protag.attack_enemy()} power!")


if __name__ == '__main__':
    main()
