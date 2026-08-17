"""
Page Object Model — anarabbas.com/labs/auto-lab
Bütün locatorlar və hərəkətlər bu sinifdə saxlanılır.
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class AutoLabPage:

    # ── TEXT BOX LOCATORS ──────────────────────────────────────────────
    FULL_NAME   = (By.ID, "fullName")
    EMAIL       = (By.ID, "userEmail")
    PASSWORD    = (By.ID, "passField")

    # ── BUTTON LOCATORS ────────────────────────────────────────────────
    PRIMARY_BTN  = (By.XPATH, "//button[normalize-space()='Primary Click']")
    DOUBLE_BTN   = (By.XPATH, "//button[normalize-space()='Double Click']")
    RIGHT_BTN    = (By.XPATH, "//button[normalize-space()='Right Click']")
    DISABLED_BTN = (By.CSS_SELECTOR, "button[disabled]")

    def __init__(self, driver):
        self.driver = driver
        self.wait   = WebDriverWait(driver, 10)

    # ── TEXT BOX ACTIONS ───────────────────────────────────────────────
    def enter_full_name(self, name: str):
        field = self.wait.until(EC.visibility_of_element_located(self.FULL_NAME))
        field.clear()
        field.send_keys(name)

    def enter_email(self, email: str):
        field = self.wait.until(EC.visibility_of_element_located(self.EMAIL))
        field.clear()
        field.send_keys(email)

    def enter_password(self, password: str):
        field = self.wait.until(EC.visibility_of_element_located(self.PASSWORD))
        field.clear()
        field.send_keys(password)

    def get_full_name_value(self) -> str:
        return self.driver.find_element(*self.FULL_NAME).get_attribute("value")

    def get_email_value(self) -> str:
        return self.driver.find_element(*self.EMAIL).get_attribute("value")

    def get_password_value(self) -> str:
        return self.driver.find_element(*self.PASSWORD).get_attribute("value")

    # ── BUTTON ACTIONS ─────────────────────────────────────────────────
    def click_primary(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.PRIMARY_BTN))
        btn.click()

    def double_click(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.DOUBLE_BTN))
        ActionChains(self.driver).double_click(btn).perform()

    def right_click(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.RIGHT_BTN))
        ActionChains(self.driver).context_click(btn).perform()

    def is_disabled_btn_disabled(self) -> bool:
        btn = self.driver.find_element(*self.DISABLED_BTN)
        return not btn.is_enabled()
