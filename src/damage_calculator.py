class DamageCalculator:
        def __init__(self, characterData, enemyData, damageTypeMultipliers):
            self.characterData = characterData
            self.enemyData = enemyData
            self.damageTypeMultipliers = damageTypeMultipliers

        # Final damage calculation method that combines all calculations
        # This method is called from main.py to perform the damage calculation
        def finalDamageCalculation(self, characterName, exSkillLevel, enemyName, atk, mood):
            # Calculate the damage multipliers
            exSkillMultiplier = self.getExSkillMultiplier(characterName, exSkillLevel)
            damageTypeMultiplier = self.getDamageTypeMultiplier(characterName, enemyName)
            damageFloor = self.getDamageFloor(characterName)

            # Calculate the damage values
            maximumDamage = self.maximumDamage(atk, mood, damageTypeMultiplier, exSkillMultiplier)
            averageDamage = self.averageDamage(atk, mood, damageTypeMultiplier, exSkillMultiplier, damageFloor)
            minimumDamage = self.minimumDamage(atk, mood, damageTypeMultiplier, exSkillMultiplier, damageFloor)

            # Print the damage results
            self.printDamage(characterName, exSkillLevel, enemyName, maximumDamage, averageDamage, minimumDamage)

        # Gets the damage multiplier for the character's EX Skill based on level
        def getExSkillMultiplier(self, characterName, exSkillLevel):
            return self.characterData.dictionary[characterName]["exSkillMultipliers"][exSkillLevel - 1]
        
        # Gets the damage type multiplier based on the character's damage type and the enemy's armor type
        def getDamageTypeMultiplier(self, characterName, enemyName):
            damageType = self.characterData.dictionary[characterName]["damageType"]
            armorType = self.enemyData.dictionary[enemyName]["armorType"]
            return self.damageTypeMultipliers.dictionary[damageType][armorType]

        # Calculates the damage floor based on the character's stability
        def getDamageFloor(self, characterName):
            return ((self.characterData.dictionary[characterName]["stability"]) / (self.characterData.dictionary[characterName]["stability"] + 1000)) + 0.2

        # Calculates the maximum damage of the EX Skill
        def maximumDamage(self, atk, mood, damageTypeMultiplier, exSkillMultiplier):
            return atk * mood * damageTypeMultiplier * exSkillMultiplier
        
        # Calculates the average damage of the EX Skill
        def averageDamage(self, atk, mood, damageTypeMultiplier, exSkillMultiplier, damageFloor):
            return ((1 + damageFloor) / 2) * (atk * mood * damageTypeMultiplier * exSkillMultiplier)
        
        # Calculates the minimum damage of the EX Skill
        def minimumDamage(self, atk, mood, damageTypeMultiplier, exSkillMultiplier, damageFloor):
            return (damageFloor) * (atk * mood * damageTypeMultiplier * exSkillMultiplier)

        # Prints the damage results for the character's EX Skill
        def printDamage(self, characterName, exSkillLevel, enemyName, maxDamage, avgDamage, minDamage):
            print(f"\n{characterName}'s EX Skill level {exSkillLevel} against {enemyName}: ")
            print(f"Maximum Damage: {maxDamage:.0f}")
            print(f"Average Damage: {avgDamage:.0f}")
            print(f"Minimum Damage: {minDamage:.0f}")