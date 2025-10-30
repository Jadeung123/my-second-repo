from character import Character

def main():
    hero = Character("Knight", 30, 5)
    enemy = Character("Goblin", 20, 3)
    another_enemy = Character("another_Goblin", 20, 3)

    print(hero)
    print(enemy)
    print(another_enemy)
    print()

    while hero.is_alive() and (enemy.is_alive() or another_enemy.is_alive()):
        hero.attack(enemy)
        if enemy.is_alive():
            enemy.attack(hero)
        print(hero)
        print(enemy)
        hero.attack(another_enemy)
        if another_enemy.is_alive():
            another_enemy.attack(hero)
        print(hero)
        print(another_enemy)
        print()

    print("Battle over!")
    if hero.is_alive():
        print(f"{hero.name} wins!")
    else:
        print(f"{enemy.name} & {another_enemy.name} wins!")

if __name__ == "__main__":
    main()
