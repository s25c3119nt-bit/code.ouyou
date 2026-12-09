class Character:
    def __init__(self, cname, cage):
        self.name = cname
        self.age = cage

    def self_intro(self):
        print(f"My name is {self.name}. I'm {self.age} years old.")


class PlayerCharacter(Character):
    def __init__(self, cname, cage, chp, cmp):
        super().__init__(cname, cage)
        self.hp = chp
        self.mp = cmp

    def self_intro2(self):
        print(f"My HP is {self.hp} and MP is {self.mp}.")


class Warrior(PlayerCharacter):
    def __init__(self, cname, cage, chp, cmp):
        super().__init__(cname, cage, chp, cmp)
        self.job = "Warrior"

    def weapon_attack(self):
        print(f"{self.name} ({self.job}, HP:{self.hp}) attacks with a sword!")


class Wizard(PlayerCharacter):
    def __init__(self, cname, cage, chp, cmp):
        super().__init__(cname, cage, chp, cmp)
        self.job = "Wizard"

    def magic_attack(self):
        print(f"{self.name} ({self.job}, HP:{self.hp}, MP:{self.mp}) casts magic!")


class Priest(PlayerCharacter):
    def __init__(self, cname, cage, chp, cmp):
        super().__init__(cname, cage, chp, cmp)
        self.job = "Priest"

    def holy_attack(self):
        print(f"{self.name} ({self.job}, HP:{self.hp}, MP:{self.mp}) uses holy power!")


if __name__ == "__main__":
    warrior = Warrior("42", 20, 150, 20)
    wizard = Wizard("Tokyo", 19, 90, 120)
    priest = Priest("tyokoyam", 21, 110, 100)

    for player in (warrior, wizard, priest):
        player.self_intro()
        player.self_intro2()
        print(f"Job: {player.job}")

    warrior.weapon_attack()
    wizard.magic_attack()
    priest.holy_attack()
