"""
Selenium Homework-3 · TEXT BOX testləri
Sayt: anarabbas.com/labs/auto-lab
"""

import pytest
from pages.auto_lab_page import AutoLabPage


class TestTextBox:
    """Text Box bölməsinin bütün input sahələrini yoxlayır."""

    def test_full_name_input(self, driver):
        """Full Name sahəsinə mətn yazılır və dəyər yoxlanılır."""
        page = AutoLabPage(driver)
        page.enter_full_name("Fatima Qarayeva")
        assert page.get_full_name_value() == "Fatima Qarayeva", \
            "Full Name sahəsindəki dəyər gözlənilənlə uyğun deyil"

    def test_email_input(self, driver):
        """Email sahəsinə düzgün email ünvanı yazılır."""
        page = AutoLabPage(driver)
        page.enter_email("fatima@test.com")
        assert page.get_email_value() == "fatima@test.com", \
            "Email sahəsindəki dəyər gözlənilənlə uyğun deyil"

    def test_password_input(self, driver):
        """Password sahəsinə şifrə yazılır."""
        page = AutoLabPage(driver)
        page.enter_password("Test@12345")
        assert page.get_password_value() == "Test@12345", \
            "Password sahəsindəki dəyər gözlənilənlə uyğun deyil"

    def test_all_fields_filled(self, driver):
        """Bütün 3 sahə ardıcıl doldurulur."""
        page = AutoLabPage(driver)
        page.enter_full_name("Fatima Qarayeva")
        page.enter_email("fatima@test.com")
        page.enter_password("Test@12345")

        assert page.get_full_name_value() == "Fatima Qarayeva"
        assert page.get_email_value()      == "fatima@test.com"
        assert page.get_password_value()   == "Test@12345"

    def test_clear_and_retype_full_name(self, driver):
        """Sahəni silüb yenidən yazmaq mümkündür."""
        page = AutoLabPage(driver)
        page.enter_full_name("Köhnə ad")
        page.enter_full_name("Yeni ad")       # clear() daxildir
        assert page.get_full_name_value() == "Yeni ad"
