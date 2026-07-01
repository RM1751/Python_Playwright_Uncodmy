import pytest
from pages.blog import Blog


@pytest.mark.smoke
def test_validate_categories(page):

    blog = Blog(page)

    blog.validate_categories()