def reverse_and_every_second(text):
    reversed_text = text[::-1]
    every_second_character = text[1::2]
    return reversed_text, every_second_character


def squares_of_even_numbers(numbers):
    return [number ** 2 for number in numbers if number % 2 == 0]


def character_frequency(text):
    frequency = {}

    for character in text:
        frequency[character] = frequency.get(character, 0) + 1

    return frequency


def lists_to_dictionary(keys, values):
    return dict(zip(keys, values))

def print_items_one_by_one(items):
    item_iterator = iter(items)

    try:
        while True:
            item = next(item_iterator)
            print(item)
    except StopIteration:
        print("The list has ended.")


def is_palindrome(text):
    return text == text[::-1]

def second_largest(numbers):
    largest = None
    second = None

    for number in numbers:
        if largest is None or number > largest:
            second = largest
            largest = number
        elif number != largest and (second is None or number > second):
            second = number

    return second



print(second_largest([10, 20, 20, 8, 5]))
print(second_largest([7, 7, 7]))

print(is_palindrome("level"))
print(is_palindrome("hello"))

print_items_one_by_one([10, 20, 30])

subjects = ["Python", "C++", "Math"]
marks = [85, 90, 88]
print(lists_to_dictionary(subjects, marks))
print(character_frequency("banana"))
print(squares_of_even_numbers([1, 2, 3, 4, 5, 6]))
print(reverse_and_every_second("Python"))