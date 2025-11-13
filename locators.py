from selenium import webdriver
from selenium.webdriver.common.by import By
import sys
from pathlib import Path
sys.path[0] = str(Path(sys.path[0]).parent)
from data import test_random_listing_name # type: ignore

BASE_URL = 'https://qa-desk.stand.praktikum-services.ru/'
HOME_PAGE_LOGIN_BUTTON = (By.XPATH,'.//button[text()="Вход и регистрация"]')
REGISTER_BUTTON = (By.XPATH,'.//button[text() = "Нет аккаунта"]')
EMAIL_INPUT = (By.XPATH,'.//input[@name = "email"]')
PASSWORD_INPUT = (By.XPATH,'.//input[@name = "password"]')
REPEAT_PASSWORD_INPUT =(By.XPATH,'.//input[@name = "submitPassword"]')
REGISTER_OR_LOGIN_HEADER  =(By.XPATH,'.//h1') 
CREATE_ACCOUNT_BUTTON = (By.XPATH,'.//button[text() = "Создать аккаунт"]')
PROFILE_PICTURE = (By.XPATH,'.//button[@class = "circleSmall"]')
USERNAME_TEXT = (By.XPATH,'.//h3[@class = "profileText name"]')
ERROR_REGISTER_ELEMENTS = (By.XPATH,".//div[contains(@class, 'input_inputError')]")
REGISTER_ERROR_TEXT = (By.XPATH,".//span[text() = 'Ошибка']")
LOGIN_BUTTON = (By.XPATH,".//button[text() = 'Войти']")
LOGOUT_BUTTON = (By.XPATH, ".//button[text() = 'Выйти']")
CREATE_LISTING_BUTTON = (By.XPATH, ".//button[text() = 'Разместить объявление']")
LOGIN_POPUP = (By.XPATH, ".//form[@class = 'popUp_shell__LuyqR']")
LISTING_NAME = (By.XPATH, ".//input[@placeholder = 'Название']")
NEW_LISTING_HEADER = (By.XPATH,'.//h1[text()= "Новое объявление"]')
DROPDOWN_ARROW_GOODS_TYPE = (By.XPATH,".//input[@name = 'category']//parent::div//button[contains(@class, 'dropDownMenu_arrowDown')]")
DROPDOWN_ARROW_CITY = (By.XPATH,".//input[@name = 'city']//parent::div//button[contains(@class, 'dropDownMenu_arrowDown')]")
DROPDOWN_MENU = (By.XPATH,".//div[contains(@class, 'dropDownMenu_options')]")
DROPDOWN_ELEMENTS = (By.XPATH,".//div[contains(@class,'dropDownMenu_options')]//button[contains(@class, 'dropDownMenu')]")
RADIO_INPUT_GOODS_TYPE_USED = (By.XPATH,'.//div[contains(@class, "radioUnput_inputRegular")]')
GOODS_DESCRIPTION = (By.XPATH,'.//textarea[@placeholder = "Описание товара"]')
GOODS_PRICE = (By.XPATH,'.//input[@placeholder = "Стоимость"]')
SUBMIT_LISTING_BUTTON = (By.XPATH,'.//button[@type = "submit"]')
LISTING_CARD = (By.XPATH,'.//div[@class = "card"]')
CREATED_LISTING = (By.XPATH,f".//h2[text() = '{test_random_listing_name}']")
ALL_LISTINGS = (By.XPATH,'.//div[contains(@class, "profilePage_listningBlock")]')