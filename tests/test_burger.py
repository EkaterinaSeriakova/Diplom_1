import pytest
from unittest.mock import Mock

from praktikum.burger import Burger
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING
from test_data import (
    BUN_NAME, BUN_PRICE,
    SAUCE_NAME, SAUCE_PRICE,
    FILLING_NAME, FILLING_PRICE,
)


class TestBurger:

    def test_set_buns_saves_bun(self, burger, mock_bun):
        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun

    def test_add_ingredient_appends_to_list(self, burger, mock_sauce):
        burger.add_ingredient(mock_sauce)
        assert burger.ingredients == [mock_sauce]

    def test_remove_ingredient_removes_by_index(self, burger, mock_sauce, mock_filling):
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)
        burger.remove_ingredient(1)
        assert burger.ingredients == [mock_sauce]

    @pytest.mark.parametrize("old_index, new_index", [
        (0, 1),
        (1, 0),
        (0, 0),
    ])
    def test_move_ingredient_moves_item_to_new_place(self, burger, old_index, new_index):
        first, second = Mock(), Mock()
        burger.add_ingredient(first)
        burger.add_ingredient(second)

        burger.move_ingredient(old_index, new_index)

        # элемент, который стоял на old_index, должен оказаться на new_index
        assert burger.ingredients[new_index] == [first, second][old_index]

    @pytest.mark.parametrize("bun_price, ingredient_prices, expected_price", [
        (100, [], 200),           # только булка, без ингредиентов: 100 * 2
        (100, [50], 250),         # булка (дважды) + один ингредиент
        (200, [100, 300], 800),   # булка (дважды) + два ингредиента
        (300, [100, 100, 100], 900),
    ])
    def test_get_price_counts_bun_twice_plus_ingredients(self, bun_price, ingredient_prices, expected_price):
        burger = Burger()
        bun = Mock()
        bun.get_price.return_value = bun_price
        burger.set_buns(bun)
        for price in ingredient_prices:
            ingredient = Mock()
            ingredient.get_price.return_value = price
            burger.add_ingredient(ingredient)
        assert burger.get_price() == expected_price

    def test_get_receipt_contains_buns_ingredients_and_price(self, burger, mock_bun, mock_sauce, mock_filling):
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)

        receipt = burger.get_receipt()

        # булка встречается дважды — верх и низ бургера
        assert receipt.count(f"(==== {BUN_NAME} ====)") == 2
        # тип ингредиента выводится в нижнем регистре: соус и начинка
        assert f"= sauce {SAUCE_NAME} =" in receipt
        assert f"= filling {FILLING_NAME} =" in receipt
        # последняя строка чека — цена: булка × 2 + все ингредиенты
        expected_price = BUN_PRICE * 2 + SAUCE_PRICE + FILLING_PRICE
        assert receipt.split("\n")[-1] == f"Price: {expected_price}"

    @pytest.mark.parametrize("ingredient_type, ingredient_name, ingredient_price", [
        (INGREDIENT_TYPE_SAUCE, SAUCE_NAME, SAUCE_PRICE),
        (INGREDIENT_TYPE_FILLING, FILLING_NAME, FILLING_PRICE),
    ])
    def test_get_receipt_shows_ingredient_type_and_name(self, ingredient_type, ingredient_name, ingredient_price):
        burger = Burger()
        bun = Mock()
        bun.get_name.return_value = BUN_NAME
        bun.get_price.return_value = BUN_PRICE
        burger.set_buns(bun)
        ingredient = Mock()
        ingredient.get_type.return_value = ingredient_type
        ingredient.get_name.return_value = ingredient_name
        ingredient.get_price.return_value = ingredient_price
        burger.add_ingredient(ingredient)

        receipt = burger.get_receipt()
        assert f"= {ingredient_type.lower()} {ingredient_name} =" in receipt
        assert f"Price: {BUN_PRICE * 2 + ingredient_price}" in receipt

    def test_get_receipt_without_ingredients(self, burger, mock_bun):
        burger.set_buns(mock_bun)

        receipt = burger.get_receipt()

        assert receipt.count(f"(==== {BUN_NAME} ====)") == 2
        assert receipt.split("\n")[-1] == f"Price: {BUN_PRICE * 2}"
