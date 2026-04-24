import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure
import time

from page.searchPage import SearchPage
from page.cartPage import CartPage


@pytest.fixture
def driver():
    """
    Фикстура для инициализации и завершения работы драйвера.
    """
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

@allure.feature("Поиск книг")
@allure.title("Тест поиска книги по названию 'Белый клык'")
@allure.severity(allure.severity_level.CRITICAL)
def test_search_by_title(driver):
    page = SearchPage(driver)

    with allure.step("Открытие главной страницы"):
        page.open()
    with allure.step("Поиск книги по названию 'Белый клык'"):
        page.search_by_title("Белый клык")
    with allure.step("Ожидание видимости элемента с классом 'product-card__title'"):
        wait = WebDriverWait(driver, 15)
        results_find = wait.until(
            EC.visibility_of_element_located((
            By.CSS_SELECTOR,
            ".product-card__title"
        ))
            )
    with allure.step("Проверка, что элемент найден"):
        assert results_find is not None

@allure.feature("Поиск книг")
@allure.title("Тест поиска книг по автору 'Пушкин'")
@allure.severity(allure.severity_level.CRITICAL)
def test_search_by_author(driver):
    page = SearchPage(driver)
        
    with allure.step("Открытие главной страницы"):
        page.open()
    with allure.step("Поиск книг по автору 'Пушкин'"):
        page.search_by_author("Пушкин")
    with allure.step("Ожидание видимости элемента с классом 'product-card__subtitle'"):
        wait = WebDriverWait(driver, 15)
        results_find = wait.until(
        EC.visibility_of_element_located((
            By.CSS_SELECTOR,
            ".product-card__subtitle"
        ))
            )
    with allure.step("Проверка, что элемент найден"):
        assert results_find is not None


@allure.feature("Корзина")
@allure.title("Добавление книги в корзину")
@allure.severity(allure.severity_level.CRITICAL)    
def test_add_to_cart(driver):
    page = CartPage(driver)

    with allure.step("Открытие главной страницы"):
        page.open()
    with allure.step("Поиск книги по названию 'Белый клык'"):
        page.search_by_title("Белый клык")
    with allure.step("Ожидание видимости элемента с классом 'product-card__title'"):
        wait = WebDriverWait(driver, 15)
        results_find = wait.until(
            EC.visibility_of_element_located((
            By.CSS_SELECTOR,
            ".product-card__title"
        ))
            )
    with allure.step("Добавление книги в корзину"):
        page.add_to_cart()
    with allure.step("Переход в корзину"):
        page.go_to_cart()
    with allure.step("Ожидание загрузки корзины и видимости элемента с количеством товаров"):
            cart_item = wait.until(
                EC.visibility_of_element_located(
                By.CSS_SELECTOR,
                ".cart-item"
            ))
    with allure.step("Проверка, что в корзине есть товары"):
            cart_items = driver.find_elements(By.CSS_SELECTOR, ".cart-item")
            assert len(cart_items) > 0
    time.sleep(5)

@allure.feature("Корзина")
@allure.title("Тест изменения количества товара в корзине")
@allure.severity(allure.severity_level.CRITICAL)    
def test_update_cart_item(driver):
    page = CartPage(driver)

    with allure.step("Открытие главной страницы"):
        page.open()
    with allure.step("Поиск книги по названию 'Белый клык'"):
        page.search_by_title("Белый клык")
    with allure.step("Ожидание видимости элемента с классом 'product-card__title'"):
        wait = WebDriverWait(driver, 15)
        results_find = wait.until(
            EC.visibility_of_element_located((
            By.CSS_SELECTOR,
            ".product-card__title"
        ))
            )
    with allure.step("Добавление книги в корзину"):
        page.add_to_cart()
    with allure.step("Переход в корзину"):
        page.go_to_cart()
    with allure.step("Ожидание загрузки корзины и видимости элемента с количеством товаров"):
        cart_item = wait.until(
            EC.visibility_of_element_located(
            By.CSS_SELECTOR,
            ".cart-item"
        ))
    with allure.step("Проверка, что в корзине есть товары"):
        cart_items = driver.find_elements(By.CSS_SELECTOR, ".cart-item")
        assert len(cart_items) > 0
    with allure.step("Изменение количества товара (увеличение на +1)"):
        page.update_cart_item()
    with allure.step("Проверка, что количество товара изменилось"):
        cart_items = driver.find_elements(By.CSS_SELECTOR, '#v-0-3')
        assert len(cart_items) == 2

@allure.feature("Корзина")
@allure.title("Тест удаления товара из корзины")
@allure.severity(allure.severity_level.CRITICAL) 
def test_delete(driver):
    page = CartPage(driver)

    with allure.step("Открытие главной страницы"):
        page.open()
    with allure.step("Поиск книги по названию 'Белый клык'"):
        page.search_by_title("Белый клык")
    with allure.step("Ожидание видимости элемента с классом 'product-card__title'"):
        wait = WebDriverWait(driver, 15)
        results_find = wait.until(
            EC.visibility_of_element_located((
            By.CSS_SELECTOR,
            ".product-card__title"
        ))
            )
    with allure.step("Добавление книги в корзину"):
        page.add_to_cart()
    with allure.step("Переход в корзину"):
        page.go_to_cart()
    with allure.step("Ожидание загрузки корзины и видимости элемента с количеством товаров"):
        cart_item = wait.until(
            EC.visibility_of_element_located(
            By.CSS_SELECTOR,
            ".cart-item"
        ))
    with allure.step("Проверка, что в корзине есть товары"):
        cart_items = driver.find_elements(By.CSS_SELECTOR, ".cart-item")
        assert len(cart_items) > 0
    with allure.step("Удаление товаров из корзины"):
        page.delete()
    with allure.step("Проверка, что корзина пустая"):
        cart_items = driver.find_elements(By.CSS_SELECTOR, ".cart-item")
        assert len(cart_items) == 0




    











