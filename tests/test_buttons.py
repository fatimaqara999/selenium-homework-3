"""
Selenium Homework-3 · BUTTONS testləri
Sayt: anarabbas.com/labs/auto-lab
"""

import pytest
from selenium.webdriver.common.by import By
from pages.auto_lab_page import AutoLabPage


class TestButtons:
    """Buttons bölməsindəki bütün düymələri yoxlayır."""

    def test_primary_button_is_visible(self, driver):
        """Primary Click düyməsi səhifədə görünür olmalıdır."""
        page = AutoLabPage(driver)
        btn = driver.find_element(*AutoLabPage.PRIMARY_BTN)
        assert btn.is_displayed(), "Primary Click düyməsi görünmür"

    def test_primary_button_click(self, driver):
        """Primary Click düyməsinə sol klik edilir."""
        page = AutoLabPage(driver)
        page.click_primary()
        # Klik uğurlu keçdi — exception yoxdur

    def test_double_click_button(self, driver):
        """Double Click düyməsinə ikiqat klik edilir."""
        page = AutoLabPage(driver)
        page.double_click()
        # Double-click uğurla icra olundu

    def test_right_click_button(self, driver):
        """Right Click düyməsinə sağ klik edilir."""
        page = AutoLabPage(driver)
        page.right_click()
        # Kontekst menyusu açılır (headless-də görünməz, amma klik icra olunur)

    def test_disabled_button_is_not_clickable(self, driver):
        """Disabled düymə deaktiv vəziyyətdə olmalıdır."""
        page = AutoLabPage(driver)
        assert page.is_disabled_btn_disabled(), \
            "Disabled düymə aktiv görünür — bu xətadır!"

    def test_disabled_button_attribute(self, driver):
        """Disabled düymənin HTML-də 'disabled' atributu mövcuddur."""
        btn = driver.find_element(*AutoLabPage.DISABLED_BTN)
        assert btn.get_attribute("disabled") is not None, \
            "Disabled atributu tapılmadı"

    def test_all_four_buttons_present(self, driver):
        """Bölmədə dörd düymənin hamısı mövcuddur."""
        page = AutoLabPage(driver)
        locators = [
            AutoLabPage.PRIMARY_BTN,
            AutoLabPage.DOUBLE_BTN,
            AutoLabPage.RIGHT_BTN,
            AutoLabPage.DISABLED_BTN,
        ]
        for loc in locators:
            btn = driver.find_element(*loc)
            assert btn.is_displayed(), f"{loc} locatoru ilə tapılan düymə görünmür"
