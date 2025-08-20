class CharacterData:
    def __init__(self):
        self.dictionary = {

            "Aru": {
                "exSkillName": "Hard-Boiled Shot",
                "exSkillMultipliers": [2.7438 + 2.9207, 3.1554 + 3.3584, 3.9781 + 4.2344, 4.3898 + 4.6727, 5.2125 + 5.5487],
                "damageType": "Explosive",
                "stability": 1988,
                "streetMultiplier": 1.2,
                "outdoorMultiplier": 1,
                "indoorMultiplier": 0.8
            },

            "Azusa": {
                "exSkillName": "Intulit Mortem",
                "exSkillMultipliers": [(0.4445 * 12) + 5.3301, (0.511 * 12) + 6.1273, (0.6445 * 12) + 7.7281, (0.844 * 12) + 8.5253, (0.844 * 12) + 10.1203],
                "damageType": "Explosive",
                "stability": 1384,
                "streetMultiplier": 1,
                "outdoorMultiplier": 0.8,
                "indoorMultiplier": 1.2
            }
        }

    def getCharacterList(self):
        # Returns a list of character names, EX Skill names, and damage types
        for index, (character, skill) in enumerate(self.dictionary.items()):
            print(f"{index + 1}. {character} - {skill.get('exSkillName')} ({skill.get('damageType')})")

class EnemyData:
    def __init__(self):
        self.dictionary = {

            "Unknown Guardian Type F": {
                "armorType": "Normal",
                "maxHp": 120,
                "atk": 116,
                "defense": 368,
                "healing": 917
            },

            "Thug (SMG)": {
                "armorType": "Light",
                "maxHp": 294,
                "atk": 42,
                "defense": 30,
                "healing": 1400
            },

            "Mass-Produced Automaton (AR)": {
                "armorType": "Heavy",
                "maxHp": 144,
                "atk": 67,
                "defense": 80,
                "healing": 1400
            },

            "Justina Follower (SMG)": {
                "armorType": "Special",
                "maxHp": 105,
                "atk": 94,
                "defense": 25,
                "healing": 1400
            },

            "Swimsuit Saint (FT)": {
                "armorType": "Elastic",
                "maxHp": 126,
                "atk": 91,
                "defense": 200,
                "healing": 1400
            }
        }

    def getEnemyList(self):
        # Returns a list of enemy names and their armor types
        for index, (enemy, armor) in enumerate(self.dictionary.items()):
            print(f"{index + 1}. {enemy} - ({armor.get('armorType')} armor)")
        
class DamageTypeMultipliers:
    def __init__(self):
        self.dictionary = {
            
            "Explosive": {
                "Normal": 1.0,
                "Light": 2.0,
                "Heavy": 1.0,
                "Special": 0.5,
                "Elastic": 0.5,
            },
            
            "Piercing": {
                "Normal": 1.0,
                "Light": 0.5,
                "Heavy": 2.0,
                "Special": 1.0,
                "Elastic": 1.0,
            },
            
            "Mystic": {
                "Normal": 1.0,
                "Light": 1.0,
                "Heavy": 0.5,
                "Special": 2.0,
                "Elastic": 1.0,
            },
            
            "Sonic": {
                "Normal": 1.0,
                "Light": 1.0,
                "Heavy": 0.5,
                "Special": 1.5,
                "Elastic": 2.0,
            }
        }