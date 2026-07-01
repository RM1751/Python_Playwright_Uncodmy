
import pytest
from pages.blog import Blog


@pytest.mark.smoke
def test_category_click_and_validate(page):

    blog = Blog(page)

    # Go to blog page
    page.goto("https://www.tranktechnologies.com/blog/")
    page.wait_for_load_state("domcontentloaded")

    # Click all & validate
    blog.validate_categories()