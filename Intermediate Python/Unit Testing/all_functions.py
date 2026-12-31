def total_list(my_list):
    total = 0
    for number in my_list:
        total += number
    return total


def backwards(my_string):
    result = ""
    for i in range(len(my_string)-1,-1,-1):
        result = result + my_string[i]
    return result

def printMm(text):
    isupper = 0
    islower = 0
    for character in text:
        if character.isupper():
            isupper += 1
        elif character.islower():
            islower += 1
    print(f"Mayusculas:{isupper} minusculas:{islower}")

def sort_bya(words):
    words = words.split("-")
    text = sorted(words)
    result = "-".join(text)
    return result


def prime_num(num):          
    if num > 1:
        for i in range(2, num):
            if num % i == 0:
                return False
        return True
    return False


def prim(nums):              
    list_prime = []
    for num in nums:
        if prime_num(num):
            list_prime.append(num)
    return list_prime
