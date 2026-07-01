

import pytest

from pages.verticle import verticle

@pytest.mark.smoke
def test_trading_option_click(page):
    vertical_page=verticle(page)
    vertical_page.trading_click()


    