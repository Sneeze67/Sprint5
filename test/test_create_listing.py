from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import sys
import pytest
from pathlib import Path
import random
sys.path[0] = str(Path(sys.path[0]).parent)
from data import test_existing_email, test_existing_email_password, test_random_listing_name, test_random_price # type: ignore
from locators import BASE_URL, HOME_PAGE_LOGIN_BUTTON, EMAIL_INPUT, PASSWORD_INPUT, PROFILE_PICTURE, REGISTER_OR_LOGIN_HEADER, LOGIN_BUTTON, CREATE_LISTING_BUTTON, NEW_LISTING_HEADER, LISTING_NAME, DROPDOWN_ARROW_GOODS_TYPE, DROPDOWN_MENU, DROPDOWN_ELEMENTS, RADIO_INPUT_GOODS_TYPE_USED, DROPDOWN_ARROW_CITY, GOODS_DESCRIPTION, GOODS_PRICE, SUBMIT_LISTING_BUTTON, LISTING_CARD,CREATED_LISTING, ALL_LISTINGS   # type: ignore


class TestCreateListing():
    def test_create_listing_logged_out_ask_to_login(self, driver):
        driver.get(BASE_URL)
        driver.find_element(*CREATE_LISTING_BUTTON).click()
        WebDriverWait(driver,3).until(expected_conditions.presence_of_element_located((REGISTER_OR_LOGIN_HEADER)))
        assert driver.find_element(*REGISTER_OR_LOGIN_HEADER).is_displayed()
    def test_create_listing_logged_in_successful_creation(self, driver):
        driver.get(BASE_URL)
        driver.find_element(*HOME_PAGE_LOGIN_BUTTON).click()
        WebDriverWait(driver,3).until(expected_conditions.visibility_of_element_located((REGISTER_OR_LOGIN_HEADER)))
        driver.find_element(*EMAIL_INPUT).send_keys(test_existing_email)
        driver.find_element(*PASSWORD_INPUT).send_keys(test_existing_email_password)
        driver.find_element(*LOGIN_BUTTON).click()
        WebDriverWait(driver,3).until(expected_conditions.visibility_of_element_located((PROFILE_PICTURE)))
        driver.find_element(*CREATE_LISTING_BUTTON).click()
        WebDriverWait(driver,3).until(expected_conditions.visibility_of_element_located((NEW_LISTING_HEADER)))
        driver.find_element(*LISTING_NAME).send_keys(test_random_listing_name)
        driver.find_element(*DROPDOWN_ARROW_GOODS_TYPE).click()
        WebDriverWait(driver,3).until(expected_conditions.visibility_of_element_located((DROPDOWN_MENU)))
        goods_type_element_random = random.choice(driver.find_elements(*DROPDOWN_ELEMENTS))
        goods_type_element_random.click()
        driver.find_element(*RADIO_INPUT_GOODS_TYPE_USED).click()
        driver.find_element(*DROPDOWN_ARROW_CITY).click()
        WebDriverWait(driver,3).until(expected_conditions.visibility_of_element_located((DROPDOWN_MENU)))
        city_random = random.choice(driver.find_elements(*DROPDOWN_ELEMENTS))
        city_random.click()
        driver.find_element(*GOODS_DESCRIPTION).send_keys(test_random_listing_name)
        driver.find_element(*GOODS_PRICE).send_keys(test_random_price)
        driver.find_element(*SUBMIT_LISTING_BUTTON).click()
        WebDriverWait(driver,3).until(expected_conditions.visibility_of_element_located((LISTING_CARD)))
        driver.find_element(*PROFILE_PICTURE).click()
        WebDriverWait(driver,3).until(expected_conditions.visibility_of_element_located((ALL_LISTINGS)))
        assert driver.find_element(*CREATED_LISTING).is_displayed()



