import pytest
from unittest.mock import Mock

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import test_data


import test_data

from praktikum.burger import Burger
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


@pytest.fixture
def burger():
    return Burger()


@pytest.fixture
def mock_bun():
    bun = Mock()
    bun.get_name.return_value = test_data.BUN_NAME
    bun.get_price.return_value = test_data.BUN_PRICE
    return bun


@pytest.fixture
def mock_sauce():
    sauce = Mock()
    sauce.get_type.return_value = test_data.SAUCE_TYPE
    sauce.get_name.return_value = test_data.SAUCE_NAME
    sauce.get_price.return_value = test_data.SAUCE_PRICE
    return sauce


@pytest.fixture
def mock_filling():
    filling = Mock()
    filling.get_type.return_value = test_data.FILLING_TYPE
    filling.get_name.return_value = test_data.FILLING_NAME
    filling.get_price.return_value = test_data.FILLING_PRICE
    return filling
