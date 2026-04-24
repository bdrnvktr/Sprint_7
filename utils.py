import random
import string

def generate_random_string(length):
    """
    Генерирует случайную строку заданной длины из букв нижнего регистра.

    :param length: длина строки
    :return: случайная строка
    """
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))