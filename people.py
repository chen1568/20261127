from lifenum import life_number


def build_numbers(names, birthdays):
    result = {}
    for i in range(len(names)):
        result[names[i]] = life_number(birthdays[i])
    return result

        
    
    