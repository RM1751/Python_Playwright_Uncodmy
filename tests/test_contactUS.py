import pytest
from pages.contactUs import Contact

@pytest.mark.smoke
def test_contact_form_fill_only(page):
    contact_page = Contact(page)
    
    contact_page.open_contact_page()
    contact_page.fill_all_fields()
    contact_page.click_submit()