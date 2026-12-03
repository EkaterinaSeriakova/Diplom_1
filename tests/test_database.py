import pytest

from praktikum.bun import Bun
from praktikum.database import Database
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


class TestDatabase:
    def test_available_buns_returns_three_buns(self):
        database = Database()
        buns = database.available_buns()
        assert len(buns) == 3
        assert all(isinstance(bun, Bun) for bun in buns)

    @pytest.mark.parametrize("name, price", [
        ["black bun", 100],
        ["white bun", 200],
        ["red bun", 300],
    ])
    def test_available_buns_contains_expected_bun(self, name, price):
        database = Database()
        buns = {bun.get_name(): bun.get_price() for bun in database.available_buns()}
        assert buns[name] == price

    def test_available_ingredients_returns_six_ingredients(self):
        database = Database()
        ingredients = database.available_ingredients()
        assert len(ingredients) == 6
        assert all(isinstance(item, Ingredient) for item in ingredients)

    @pytest.mark.parametrize("name, price, ingredient_type", [
        ["hot sauce", 100, INGREDIENT_TYPE_SAUCE],
        ["sour cream", 200, INGREDIENT_TYPE_SAUCE],
        ["chili sauce", 300, INGREDIENT_TYPE_SAUCE],
        ["cutlet", 100, INGREDIENT_TYPE_FILLING],
        ["dinosaur", 200, INGREDIENT_TYPE_FILLING],
        ["sausage", 300, INGREDIENT_TYPE_FILLING],
    ])
    def test_available_ingredients_contains_expected_ingredient(self, name, price, ingredient_type):
        database = Database()
        ingredients = database.available_ingredients()
        found = [item for item in ingredients if item.get_name() == name]
        assert len(found) == 1
        assert found[0].get_price() == price
        assert found[0].get_type() == ingredient_type

