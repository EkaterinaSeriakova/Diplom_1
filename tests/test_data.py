"""Общие тестовые данные: используются и в фикстурах (conftest.py), и в тестах."""

from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING

BUN_NAME = "black bun"
BUN_PRICE = 100

SAUCE_TYPE = INGREDIENT_TYPE_SAUCE
SAUCE_NAME = "hot sauce"
SAUCE_PRICE = 100

FILLING_TYPE = INGREDIENT_TYPE_FILLING
FILLING_NAME = "cutlet"
FILLING_PRICE = 100

# наборы булок для параметризации тестов Bun
BUNS = [
    ("black bun", 100),
    ("white bun", 200),
    ("red bun", 300),
]
