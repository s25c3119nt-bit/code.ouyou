import random
from AP12_1_25C3119 import Character, Warrior


class Monster(Character):
    def __init__(self, cname, cage, chp):
        super().__init__(cname, cage)
        self.hp = chp

    def attack(self, target):
        damage = random.randint(8, 18)
        print(f"{self.name} attacks {target.name} for {damage} damage!")
        target.defense(damage)

    def defense(self, damage):
        self.hp = max(0, self.hp - damage)
        print(f"{self.name}: HP {self.hp}")


class BattleWarrior(Warrior):
    def attack(self, target):
        damage = random.randint(12, 25)
        print(f"{self.name} attacks {target.name} for {damage} damage!")
        target.defense(damage)

    def defense(self, damage):
        self.hp = max(0, self.hp - damage)
        print(f"{self.name}: HP {self.hp}")


if __name__ == "__main__":
    player = BattleWarrior("Taro", 20, 100, 20)
    monster = Monster("Slime", 2, 65)
    player.self_intro()
    monster.self_intro()

    turn = 1
    while player.hp > 0 and monster.hp > 0:
        print(f"--- Turn {turn} ---")
        player.attack(monster)
        if monster.hp == 0:
            break
        monster.attack(player)
        turn += 1

    if player.hp > 0:
        print(f"{player.name} wins!")
    else:
        print(f"{monster.name} wins!")