# Module 5 - Advanced Python
# Module Project: Defeat the Evil Wizard

import random

# Base Character class
class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health  
        self.avoids_next_attack = False
        self.is_bound = False

    def attack(self, opponent, min_damage=None, max_damage=None):
        # default damage range = attack power +- 20%
        if min_damage is None or max_damage is None:
            min_damage = int(self.attack_power * 0.8)
            max_damage = int(self.attack_power * 1.2)

        min_damage = int(min_damage)
        max_damage = int(max_damage)

        damage = random.randint(min_damage, max_damage)

        opponent.take_damage(damage)
        print(f"{self.name} attacks {opponent.name} for {damage} damage!")
        
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")

    def take_damage(self, damage):
        if self.avoids_next_attack:
            print(f'{self.name} avoided the attack!')
            self.avoids_next_attack = False                      # Avoid 1 attack
            return
        
        self.health -= damage

    def display_stats(self):
        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}")

# Warrior class (inherits from Character)
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25)

    # Special Ablitiy 1: Heavy Strike - Deal 3x Damage
    def heavy_strike(self, opponent):
        min_damage = self.attack_power * 2.5
        max_damage = self.attack_power * 3
        print(f'{self.name} uses Heavy Strike!')
        self.attack(opponent, min_damage, max_damage)

    # Special Ability 2: Rest
    def rest(self):
        potion(self)

# Mage class (inherits from Character)
class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)

    # Special Ability 1: Fire Blast (Damage x 2)
    def fire_blast(self, opponent):
        min_damage = self.attack_power * 1.5
        max_damage = self.attack_power * 2
        print(f'{self.name} casts Fire Blast!')
        self.attack(opponent, min_damage, max_damage)

    # Special Ability 2: Bind (Prevents Movement for 1 turn / no damage)
    def bind(self, opponent):
        opponent.is_bound = True
        print(f'{self.name} binds {opponent.name}! They cannot move the next turn.')
        

# EvilWizard class (inherits from Character)
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)

    def regenerate(self):
        self.health += 5
        print(f"{self.name} regenerates 5 health! Current health: {self.health}")

# Create Archer class
class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health=120, attack_power=30)

    # Special Ability 1: Quick Shot - double arrow attack
    def double_shot(self, opponent):
        print(f'{self.name} fires two quick arrows!')
        self.attack(opponent)
        if opponent.health > 0:
            self.attack(opponent)

    # Special Ability 2: Evasion
    def evade(self):
        self.avoids_next_attack = True
        print(f'{self.name} prepares to evade the next attack.')


# Create Paladin class 
class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=20)
        self.is_blocking = False

    # Special Ability 1: Serene Grace - Heal Self
    def serene_grace(self):
        heal(self, 60)

    # Special Ability 2: Divine Sheild - Blocks Next Attack
    def divine_sheild(self):
        self.avoids_next_attack = True
        print(f'{self.name} raises a divine shield!')



# Heal Mechanic - restores health but does not exceed maximum
def heal(player, amount):
    old_health = player.health
    player.health = min(player.health + amount, player.max_health)
    healed = player.health - old_health
    print(f'{player.name} has been healed {healed} HP.')

def potion(player):
    heal(player, 30)


# Character
def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer") 
    print("4. Paladin")  

    class_choice = input("Enter the number of your class choice: ")
    name = input("Enter your character's name: ")

    if class_choice == '1':
        return Warrior(name)
    elif class_choice == '2':
        return Mage(name)
    elif class_choice == '3':
        return Archer(name)
    elif class_choice == '4':
        return Paladin(name)
    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)

#Battle
def battle(player, wizard):
    while wizard.health > 0 and player.health > 0:
        print("\n--- Your Turn ---")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. View Stats")

        choice = input("Choose an action: ")

        if choice == '1':
            player.attack(wizard)
        elif choice == '2':
            # Paladin Abilities
            if isinstance(player, Paladin):
                print('1. Serene Grace (Heal 60 HP)')
                print('2. Divine Shield (Block next attack)')
                ability_choice = input('Choose an ability: ')

                if ability_choice == '1':
                    player.serene_grace()
                elif ability_choice == '2':
                    player.divine_sheild()
                else:
                    print('Invalid ability choice')
            
            # Archer Abilities
            elif isinstance(player, Archer):
                print('1. Double Shot (Attack twice)')
                print('2. Evasion (Evade next attack)')
                ability_choice = input('Choose an ability: ')

                if ability_choice == '1':
                    player.double_shot(wizard)
                elif ability_choice == '2':
                    player.evade()
                else:
                    print('Invalid ability choice.')

            # Mage Abilities
            elif isinstance(player, Mage):
                print('1. Fire Blast (Double Damage)')
                print('2. Bind (Immobilize enemy for 1 turn)')
                ability_choice = input('Choose an ability: ')

                if ability_choice == '1':
                    player.fire_blast(wizard)
                elif ability_choice == '2':
                    player.bind(wizard)
                else:
                    print('Invalid ability choice.')

            # Warior Abilities
            elif isinstance(player, Warrior):
                print('1. Heavy Strike (Triple Damage)')
                print('2. Rest (Recover 30 HP)')
                ability_choice = input('Choose an ability: ')

                if ability_choice == '1':
                    player.heavy_strike(wizard)
                elif ability_choice == '2':
                    player.rest()
                else:
                    print('Invalid ability choice.')

            else:
                print('This class has no special abilities yet.')


        elif choice == '3':
            potion(player)
        elif choice == '4':
            player.display_stats()
            continue        #Go back to menue without ending the turn
        else:
            print("Invalid choice. Try again.")

        if wizard.health > 0:
            wizard.regenerate()

            if wizard.is_bound:
                print(f'{wizard.name} is bound and cannot act!')
                wizard.is_bound = False         # Bound for 1 turn

            else:
                wizard.attack(player)

        if player.health <= 0:
            print(f"{player.name} has been defeated!")
            break

    if wizard.health <= 0:
        print(f"The wizard {wizard.name} has been defeated by {player.name}!")

def main():
    player = create_character()
    wizard = EvilWizard("The Dark Wizard")
    battle(player, wizard)

if __name__ == "__main__":
    main()