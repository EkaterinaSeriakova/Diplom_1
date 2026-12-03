import pytest

import test_data
from praktikum.bun import Bun


class TestBun:
    @pytest.mark.parametrize("name, price", test_data.BUNS)
    def test_get_name_returns_bun_name(self, name, price):
        bun = Bun(name, price)
        assert bun.get_name() == name

    @pytest.mark.parametrize("name, price", test_data.BUNS)
    def test_get_price_returns_bun_price(self, name, price):
        bun = Bun(name, price)
        assert bun.get_price() == price
