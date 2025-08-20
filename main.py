from src.data import CharacterData, EnemyData, DamageTypeMultipliers
from src.damage_calculator import DamageCalculator
from src.cli import Menu

# Mood variable not yet accounted for the calculation
mood = 1

# CharacterData instance to access character information
characterData = CharacterData()

# EnemyData instance to access enemy information
enemyData = EnemyData()

# DamageTypeMultipliers instance to access multipliers information
damageTypeMultipliers = DamageTypeMultipliers()

# Menu instance to handle user inputs
# Pass the character data to the Menu class
menu = Menu(characterData, enemyData)

# DamageCalculator instance to perform damage calculations
# Pass the character data and damage type multipliers to the DamageCalculator class
damageCalculator = DamageCalculator(characterData, enemyData, damageTypeMultipliers)

def mainCli():
    # Header for the CLI
    print("Blue Archive Damage Calculator")
    print(
        "\nThis program calculates the damage of EX Skills for Blue Archive characters."
        "\nAs of now, it does not account for mood, buffs, debuffs or enemy defense."
        )
    
    while True:
        try:
            # Get user inputs for character name, EX Skill level, ATK, and enemy name
            # Call the getUserInput method from the Menu instance to get user inputs
            characterName, exSkillLevel, atk, enemyName = menu.getUserInput()

            # Pass the user inputs to the final damage calculation method
            # This method will perform the damage calculations and print the results
            damageCalculator.finalDamageCalculation(characterName, exSkillLevel, enemyName, atk, mood)

            # Ask if the user wants to perform another calculation
            if menu.anotherCalculation() == True:
                continue
            else:
                break

        except KeyboardInterrupt:
            print("\nExiting the program.")
        except ValueError as e:
            print(f"Invalid input: {e}")
        except Exception as e:
            print(f"An error occurred: {e}")

# Entry point for the CLI, comment this out if you want to use the GUI instead
if __name__ == "__main__":
    mainCli()
