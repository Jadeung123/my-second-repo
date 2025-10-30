import random

class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

    def attack(self, other):
        random_attack_power = random.randint(30, 90)/100 * self.attack_power
        other.hp -= random_attack_power
        print(f"{self.name} attacks {other.name} for {random_attack_power} damage!")

    def is_alive(self):
        return self.hp > 0

    def __str__(self):
        return f"{self.name}: {self.hp} HP"
