class Menu:
    # Menu class to handle user inputs for the CLI
    def __init__(self, characterData, enemyData):
        self.characterData = characterData
        self.enemyData = enemyData

    def getUserInput(self):
        # Get user inputs for character name, EX Skill level, ATK, and enemy name
        characterName = self.getCharacterName()
        exSkillLevel = self.getExSkillLevel()
        atk = self.getAtk()
        enemyName = self.getEnemyName()
        return characterName, exSkillLevel, atk, enemyName

    def getCharacterName(self):
        while True:
            print("\nAvaliable students:")
            # Display the list of characters and their EX Skills
            self.characterData.getCharacterList()
            # Prompt the user to select a character by name
            characterName = input("Select a student by entering its name: ")
            if characterName in self.characterData.dictionary:
                return characterName
            else:
                print("Invalid student name. Please try again.")
    
    def getExSkillLevel(self):
        while True:
            # Prompt the user to enter the EX Skill level
            exSkillLevel = int(input("\nEnter the EX Skill level (1-5): "))
            if 1 <= exSkillLevel <= 5:
                return exSkillLevel
            else: 
                print("Invalid level. Please enter a number between 1 and 5.")

    def getAtk(self):
        while True:
            # Prompt the user to enter the ATK value
            try:
                atk = float(input("\nEnter the student's ATK: "))
                if atk >= 0:
                    return atk
                else:
                    print("ATK must be a non-negative number. Please try again.")
            except ValueError:
                print("Invalid input. Please enter a valid number for ATK.")

    def getEnemyName(self):
        while True:
            print("\nAvaliable enemies:")
            # Display the list of enemies and their EX Skills
            self.enemyData.getEnemyList()
            # Prompt the user to select a enemy by name
            enemyName = input("Select a enemy by entering its name: ")
            if enemyName in self.enemyData.dictionary:
                return enemyName
            else:
                print("Invalid enemy name. Please try again.")

    def getTerrainType(self):
        while True:
            # Display the available terrain types
            print("\nEnter the terrain type:")
            print("1. Street Terrain")
            print("2. Outdoor Terrain")
            print("3. Indoor Terrain")
            # Prompt the user to select a terrain type
            try:
                option = int(input("Enter the number corresponding to the terrain type: "))
                match option:
                    case 1:
                        return "Street"
                    case 2:
                        return "Outdoor"
                    case 3:
                        return "Indoor"
                    case _:
                        print("Invalid option. Please try again.")
            except ValueError:
                print("Invalid input. Please enter a number between 1 and 4.")
    
    def anotherCalculation(self):
        # Ask if the user wants to perform another calculation
        another_calculation = input("\nPerform another calculation? (y/n): ")
        if another_calculation.lower() not in ['y', 'n']:
            print("Invalid input. Please enter 'y' or 'n'.")
            return self.anotherCalculation()
        else:
            # Return True if the user wants to perform another calculation, False otherwise
            if another_calculation.lower() == 'n':
                print("Exiting the program.")
                return False
            else:
                return True