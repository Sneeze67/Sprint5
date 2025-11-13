from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import sys

import pytest
from pathlib import Path
sys.path[0] = str(Path(sys.path[0]).parent)
from data import  test_email,test_password,test_wrong_email, test_existing_email # type: ignore
from locators import BASE_URL,HOME_PAGE_LOGIN_BUTTON,REGISTER_BUTTON,EMAIL_INPUT,PASSWORD_INPUT,REPEAT_PASSWORD_INPUT,REGISTER_OR_LOGIN_HEADER,CREATE_ACCOUNT_BUTTON,PROFILE_PICTURE,USERNAME_TEXT, ERROR_REGISTER_ELEMENTS, REGISTER_ERROR_TEXT # type: ignore

class TestRegister():
    
    def test_register_user_succesful_registration(self, driver):
        driver.get(BASE_URL)
        driver.find_element(*HOME_PAGE_LOGIN_BUTTON).click()
        WebDriverWait(driver,3).until(expected_conditions.visibility_of_element_located((REGISTER_OR_LOGIN_HEADER)))
        driver.find_element(*REGISTER_BUTTON).click()
        WebDriverWait(driver,3).until(expected_conditions.visibility_of_element_located((REGISTER_OR_LOGIN_HEADER)))
        driver.find_element(*EMAIL_INPUT).send_keys(test_email)
        driver.find_element(*PASSWORD_INPUT).send_keys(test_password)
        driver.find_element(*REPEAT_PASSWORD_INPUT).send_keys(test_password)
        driver.find_element(*CREATE_ACCOUNT_BUTTON).click()
        WebDriverWait(driver,3).until(expected_conditions.visibility_of_element_located((PROFILE_PICTURE)))
        assert driver.find_element(*USERNAME_TEXT).text == 'User.'
        assert driver.find_element(*PROFILE_PICTURE).is_displayed()
        
    def test_register_wrong_email_unsucessful_registration(self, driver):
        driver.get(BASE_URL)
        driver.find_element(*HOME_PAGE_LOGIN_BUTTON).click()
        WebDriverWait(driver,3).until(expected_conditions.visibility_of_element_located((REGISTER_OR_LOGIN_HEADER)))
        driver.find_element(*REGISTER_BUTTON).click()
        WebDriverWait(driver,3).until(expected_conditions.visibility_of_element_located((REGISTER_OR_LOGIN_HEADER)))
        driver.find_element(*EMAIL_INPUT).send_keys(test_wrong_email)
        driver.find_element(*PASSWORD_INPUT).send_keys(test_password)
        driver.find_element(*REPEAT_PASSWORD_INPUT).send_keys(test_password)
        driver.find_element(*CREATE_ACCOUNT_BUTTON).click()
        WebDriverWait(driver,3).until(expected_conditions.presence_of_element_located((REGISTER_ERROR_TEXT)))
        error_elements = driver.find_elements(*ERROR_REGISTER_ELEMENTS)
        assert len(error_elements) == 3
        for i in error_elements:
            assert i.value_of_css_property('border-bottom-color') == 'rgba(255, 105, 114, 1)' and i.value_of_css_property('border-left-color') == "rgba(255, 105, 114, 1)" and i.value_of_css_property('border-right-color') == 'rgba(255, 105, 114, 1)' and i.value_of_css_property('border-top-color') == 'rgba(255, 105, 114, 1)'
        assert driver.find_element(*REGISTER_ERROR_TEXT).is_displayed()

    def test_register_with_existing_email_unsuccessful_registration(self, driver):
        driver.get(BASE_URL)
        driver.find_element(*HOME_PAGE_LOGIN_BUTTON).click()
        WebDriverWait(driver,3).until(expected_conditions.visibility_of_element_located((REGISTER_OR_LOGIN_HEADER)))
        driver.find_element(*REGISTER_BUTTON).click()
        WebDriverWait(driver,3).until(expected_conditions.visibility_of_element_located((REGISTER_OR_LOGIN_HEADER)))
        driver.find_element(*EMAIL_INPUT).send_keys(test_existing_email)
        driver.find_element(*PASSWORD_INPUT).send_keys(test_password)
        driver.find_element(*REPEAT_PASSWORD_INPUT).send_keys(test_password)
        driver.find_element(*CREATE_ACCOUNT_BUTTON).click()
        WebDriverWait(driver,3).until(expected_conditions.presence_of_element_located((REGISTER_ERROR_TEXT)))
        error_elements = driver.find_elements(*ERROR_REGISTER_ELEMENTS)
        assert len(error_elements) == 3
        for i in error_elements:
            assert i.value_of_css_property('border-bottom-color') == 'rgba(255, 105, 114, 1)' and i.value_of_css_property('border-left-color') == "rgba(255, 105, 114, 1)" and i.value_of_css_property('border-right-color') == 'rgba(255, 105, 114, 1)' and i.value_of_css_property('border-top-color') == 'rgba(255, 105, 114, 1)'
        assert driver.find_element(*REGISTER_ERROR_TEXT).is_displayed()
        