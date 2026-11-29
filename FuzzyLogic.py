def clamp(value):
    return max(0.0, min(1.0, value))

def low_health(hp):
    return clamp((50 - hp) / 30)
def medium_health(hp):
    return max(0.0, 1 - abs(hp - 50) / 30)
def high_health(hp):
    return clamp((hp - 50) / 30)
def enemy_near(distance):
    return clamp((10 - distance) / 8)




def fuzzy_logic(hp, distance):
    low = low_health(hp)
    medium = medium_health(hp)
    high = high_health(hp)
    near_enemy = enemy_near(distance)

    scores = {
        "RETREAT": min(low, near_enemy),
        "DEFEND": min(medium, near_enemy),
        "ATTACK": min(high, near_enemy),
    }

    
    if max(scores.values()) != 0:
        return max(scores, key=scores.get)
    else:
        return("EXPLORATION")
    

print(fuzzy_logic(20, 3))
print(fuzzy_logic(50, 3))
print(fuzzy_logic(90, 3))
print(fuzzy_logic(90, 15))
        