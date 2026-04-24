from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
import allure


class SearchPage:
    """
    Класс для взаимодействия с полем "поиск" интернет‑магазина
    """

    def __init__(self, driver):
        """
        Конструктор класса AuthPage.

        :param driver: WebDriver — объект драйвера Selenium.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 5)

    @allure.step("Открытие страницы 'Читай-город'")
    def open(self):
        """
        Открывает страницу интернет-магазина.
        """
        self.driver.get("https://www.chitai-gorod.ru/")
        
    @allure.step("Поиск книги по названию {book_title}")
    def search_by_title(self, book_title):
        """
        Вводит название книги в поле ввода
        
        :param book_title: str
        """
        search_input = self.driver.find_element(By.CSS_SELECTOR, "#app-search")
        search_input.send_keys(book_title)
        self.driver.find_element(By.CSS_SELECTOR,"button[type='submit']").click()

    @allure.step("Поиск книги по автору {author}")
    def search_by_author(self, author):
        """
        Вводит название автора в поле ввода
        
        :param author: str
        """
        search_input = self.driver.find_element(By.CSS_SELECTOR, "#app-search")
        search_input.send_keys(author)
        self.driver.find_element(By.CSS_SELECTOR,"button[type='submit']").click()
