from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import sys
import pytest
from pathlib import Path
sys.path[0] = str(Path(sys.path[0]).parent)
from data import test_existing_email, test_existing_email_password # type: ignore
from locators import BASE_URL, HOME_PAGE_LOGIN_BUTTON, EMAIL_INPUT, PASSWORD_INPUT, PROFILE_PICTURE,USERNAME_TEXT ,REGISTER_OR_LOGIN_HEADER, LOGIN_BUTTON # type: ignore


class TestLogin():
    def test_login_successful_login(self, driver):
        driver.get(BASE_URL)
        driver.find_element(*HOME_PAGE_LOGIN_BUTTON).click()
        WebDriverWait(driver,3).until(expected_conditions.visibility_of_element_located((REGISTER_OR_LOGIN_HEADER)))
        driver.find_element(*EMAIL_INPUT).send_keys(test_existing_email)
        driver.find_element(*PASSWORD_INPUT).send_keys(test_existing_email_password)
        driver.find_element(*LOGIN_BUTTON).click()
        WebDriverWait(driver,3).until(expected_conditions.visibility_of_element_located((PROFILE_PICTURE)))
        assert driver.find_element(*USERNAME_TEXT).text == 'User.'
        assert driver.find_element(*PROFILE_PICTURE).is_displayed()
        
