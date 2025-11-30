from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


def test_add_to_cart_button_present(browser):
    # Открываем страницу товара
    link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
    browser.get(link)

    # Для визуальной проверки языка - раскомментируйте следующую строку:
    #time.sleep(30)

    # Проверяем наличие кнопки добавления в корзину
    add_to_cart_button = WebDriverWait(browser, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".btn-add-to-basket"))
    )

    # Утверждение, что кнопка существует на странице
    assert add_to_cart_button is not None, "Add to cart button is not found on the page"

    # Дополнительная проверка, что кнопка видима и кликабельна
    assert add_to_cart_button.is_displayed(), "Add to cart button is not visible"
    assert add_to_cart_button.is_enabled(), "Add to cart button is not enabled"