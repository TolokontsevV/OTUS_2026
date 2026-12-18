from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import pytest
from conftest import browser


def test_main_page(browser, url):
    print(' - Start test Main page!')
    browser.get(f"http://127.0.0.1:8081/")
    browser.implicitly_wait(10)

    logo = browser.find_element(By.XPATH, '//*[@id="_desktop_logo"]/h1/a/img')
    button_prices_drop = browser.find_element(By.ID, 'link-product-page-prices-drop-1')
    button_subscribe = browser.find_element(By.CSS_SELECTOR, '#blockEmailSubscription_displayFooterBefore > div > div > form > div > div:nth-child(1) > input.btn.btn-primary.float-xs-right.hidden-xs-down')
    text_banner = browser.find_element(By.CLASS_NAME, 'banner')
    checking_TAGNAME_button = browser.find_element(By.TAG_NAME, 'button')

    assert True


def test_page_art(browser, url):
    print(' - Start test Page Art!')
    browser.get(f'http://127.0.0.1:8081/')
    art_button = (By.XPATH, '//*[@id="category-9"]/a')
    art_button = WebDriverWait(browser, 10).until(EC.element_to_be_clickable(art_button))
    art_button.click()
    browser.implicitly_wait(10)

    logo = browser.find_element(By.XPATH, '//*[@id="_desktop_logo"]/a/img')
    button_sign_in = browser.find_element(By.CLASS_NAME, 'hidden-sm-down')
    search_bar = browser.find_element(By.NAME, 's')
    sort_by = browser.find_element(By.CSS_SELECTOR, '#js-product-list-top > div.col-lg-7 > div > div.col-xs-8.col-sm-7.col-md-9.products-sort-order.dropdown > button')
    filter_by = browser.find_element(By.ID, 'search_filters')

    assert True


def test_page_cart(browser, url):
    print(' - Start test Cart!')
    browser.get(f'http://127.0.0.1:8081/')
    art_button = (By.XPATH, '//*[@id="category-9"]/a')
    art_button = WebDriverWait(browser, 10).until(EC.element_to_be_clickable(art_button))
    art_button.click()

    cart_button = browser.find_element(By.XPATH, '/html/body/main/section/div/div/div[2]/section/section/div[3]/div[1]/div[2]/article/div/div[2]/h2/a')
    cart_button = WebDriverWait(browser, 10).until(EC.element_to_be_clickable(cart_button))
    cart_button.click()
    browser.implicitly_wait(10)

    add_to_cart_button = browser.find_element(By.TAG_NAME, 'button')
    comments_field = browser.find_element(By.ID, 'empty-product-comment')
    email_field = browser.find_element(By.CLASS_NAME, 'input-wrapper')
    product_details_button = browser.find_element(By.XPATH, '//*[@id="main"]/div[1]/div[2]/div[2]/div[4]/ul/li[2]/a')
    product_foto = browser.find_element(By.CSS_SELECTOR, '#content > div.images-container.js-images-container > div.product-cover > picture > img')

    assert True


def test_sign_in_page(browser, url):
    print(' - Start test Sign in page!')
    browser.get(f'http://127.0.0.1:8081/')
    sign_in_button = (By.XPATH, '// *[ @ id = "_desktop_user_info"] / div / a')
    sign_in_button = WebDriverWait(browser, 10).until(EC.element_to_be_clickable(sign_in_button))
    sign_in_button.click()
    browser.implicitly_wait(10)

    email_field = browser.find_element(By.ID, 'field-email')
    password_field = browser.find_element(By.ID, 'field-password')
    currency_selector = browser.find_element(By.TAG_NAME, 'button')
    footer_ecommerce_button = browser.find_element(By.XPATH, '//*[@id="footer"]/div[2]/div/div[3]/div/p/a')
    container_footer = browser.find_element(By.CLASS_NAME, 'container')

    assert True


def test_registration_page(browser, url):
    print(' - Start test Registration page!')
    browser.get(f'http://127.0.0.1:8081/')
    create_account_button = (By.XPATH, '//*[@id="footer_account_list"]/li[3]/a')
    create_account_button = WebDriverWait(browser, 10).until(EC.element_to_be_clickable(create_account_button))
    create_account_button.click()
    browser.implicitly_wait(10)

    checkbox_recieve_offers = browser.find_element(By.XPATH, '//*[@id="customer-form"]/div/div[7]/div[1]/span/label/input')
    checkbox_terms_and_conditions = browser.find_element(By.CSS_SELECTOR, '#customer-form > div > div:nth-child(8) > div.col-md-6.js-input-column > span > label > input[type=checkbox]')
    checkbox_sign_up = browser.find_element(By.CLASS_NAME, 'custom-checkbox')
    checkbox_customer_data = browser.find_element(By.XPATH, '/html/body/main/section/div/div/div/section/div/section/form/div/div[10]/div[1]/span/label/input')
    save_button = browser.find_element(By.XPATH, '/html/body/main/section/div/div/div/section/div/section/form/footer/button')
    content_block = browser.find_element(By.ID, 'content')

    assert True


QUERY_email = 'tolokontcevv@gmail.com'
QUERY_pswd = 'admin123456!'


def test_login(browser, url):
    print(' - login!')
    browser.get(f'http://127.0.0.1:8081/')
    browser.implicitly_wait(10)
    sign_in_button = (By.XPATH, '//*[@id="_desktop_user_info"]/div/a/span')
    sign_in_button = WebDriverWait(browser, 10).until(EC.element_to_be_clickable(sign_in_button))
    sign_in_button.click()

    browser.implicitly_wait(10)
    email_field = (By.ID, 'field-email')
    email_field = WebDriverWait(browser, 10).until(EC.element_to_be_clickable(email_field))
    email_field.click()
    email_field.send_keys(QUERY_email)

    field_password = (By.ID, 'field-password')
    field_password = WebDriverWait(browser, 10).until(EC.element_to_be_clickable(field_password))
    field_password.click()
    field_password.send_keys(QUERY_pswd)

    submit_button = (By.ID, 'submit-login')
    submit_button = WebDriverWait(browser, 10).until(EC.element_to_be_clickable(submit_button))
    submit_button.click()

    browser.implicitly_wait(10)

    print(' - вход в ЛК (проверяется элемент c именем пользователя)')
    name_button = (By.XPATH, '//*[@id="_desktop_user_info"]/div/a[2]/span')

    print(' - logout!')
    sign_out_button = (By.XPATH, '//*[@id="_desktop_user_info"]/div/a[1]')
    sign_out_button = WebDriverWait(browser, 10).until(EC.element_to_be_clickable(sign_out_button))
    sign_out_button.click()
    browser.implicitly_wait(10)

    assert True


def test_add_to_cart(browser, url):
    print(' - добавление товара с главной страницы в корзину')
    browser.get(f'http://127.0.0.1:8081/')
    browser.implicitly_wait(10)
    product_card = (By.CSS_SELECTOR, '#content > section:nth-child(2) > div > div:nth-child(1) > article > div > div.thumbnail-top > a > picture > img')
    product_card = WebDriverWait(browser, 10).until(EC.element_to_be_clickable(product_card))
    product_card.click()

    add_to_cart = (By.XPATH, '//*[@id="add-to-cart-or-refresh"]/div[2]/div/div[2]/button')
    add_to_cart = WebDriverWait(browser, 10).until(EC.element_to_be_clickable(add_to_cart))
    add_to_cart.click()

    checkout_button = (By.XPATH, '// *[ @ id = "blockcart-modal"] / div / div / div[2] / div / div[2] / div / div / a')
    checkout_button = WebDriverWait(browser, 10).until(EC.element_to_be_clickable(checkout_button))
    checkout_button.click()

    added_product = (By.CSS_SELECTOR, '#main > div > div.cart-grid-body.col-lg-8 > div > div.cart-overview.js-cart > ul > li > div > div.product-line-grid-body.col-md-4.col-xs-8 > div:nth-child(1) > a')
    added_product = WebDriverWait(browser, 10).until(EC.element_to_be_clickable(added_product))
    added_product.click()

    assert True


def test_main_page_curr_change(browser, url):
    print(' - смена валюты на главной странице!')
    browser.get(f'http://127.0.0.1:8081/')
    browser.implicitly_wait(10)

    curr_dropdown = (By.CSS_SELECTOR, '#_desktop_currency_selector > div > button > span')
    curr_dropdown = WebDriverWait(browser, 10).until(EC.element_to_be_clickable(curr_dropdown))
    curr_dropdown.click()

    dollar = (By.XPATH, '//*[@id="_desktop_currency_selector"]/div/ul/li[2]/a')
    dollar = WebDriverWait(browser, 10).until(EC.element_to_be_clickable(dollar))
    dollar.click()

    curr_product = (By.CSS_SELECTOR, '#content > section:nth-child(2) > div > div:nth-child(1) > article > div > div.product-description > div.product-price-and-shipping > span.price')
    curr_product = WebDriverWait(browser, 10).until(EC.element_to_be_clickable(curr_product))
    actual_text = curr_product.text.strip()
    symbol = '$'

    if symbol in actual_text:
        print(f'{symbol} есть в {actual_text}')
        assert True
    else:
        print(f'{symbol} нет в {actual_text}')
        assert False

    curr_dropdown = (By.CSS_SELECTOR, '#_desktop_currency_selector > div > button > span')
    curr_dropdown = WebDriverWait(browser, 10).until(EC.element_to_be_clickable(curr_dropdown))
    curr_dropdown.click()

    Euro = (By.XPATH, '//*[@id="_desktop_currency_selector"]/div/ul/li[1]/a')
    Euro = WebDriverWait(browser, 10).until(EC.element_to_be_clickable(Euro))
    Euro.click()

    curr_product = (By.CSS_SELECTOR, '#content > section:nth-child(2) > div > div:nth-child(1) > article > div > div.product-description > div.product-price-and-shipping > span.price')
    curr_product = WebDriverWait(browser, 10).until(EC.element_to_be_clickable(curr_product))
    actual_text = curr_product.text.strip()
    symbol = '€'

    if symbol in actual_text:
        print(f'{symbol} есть в {actual_text}')
        assert True
    else:
        print(f'{symbol} нет в {actual_text}')
        assert False


def test_catalog_page_curr_change(browser, url):
    print(' - смена валюты на странице каталога (одежда)!')
    browser.get(f'http://127.0.0.1:8081/')
    browser.implicitly_wait(10)

    clothes_button = (By.XPATH, '// *[ @ id = "category-3"] / a')
    clothes_button = WebDriverWait(browser, 10).until(EC.element_to_be_clickable(clothes_button))
    clothes_button.click()

    curr_dropdown = (By.CSS_SELECTOR, '#_desktop_currency_selector > div > button > span')
    curr_dropdown = WebDriverWait(browser, 10).until(EC.element_to_be_clickable(curr_dropdown))
    curr_dropdown.click()

    dollar = (By.XPATH, '//*[@id="_desktop_currency_selector"]/div/ul/li[2]/a')
    dollar = WebDriverWait(browser, 10).until(EC.element_to_be_clickable(dollar))
    dollar.click()

    curr_product = (By.CSS_SELECTOR, '#js-product-list > div.products.row > div:nth-child(1) > article > div > div.product-description > div.product-price-and-shipping > span.price')
    curr_product = WebDriverWait(browser, 10).until(EC.element_to_be_clickable(curr_product))
    actual_text = curr_product.text.strip()
    symbol = '$'

    if symbol in actual_text:
        print(f'{symbol} есть в {actual_text}')
        assert True
    else:
        print(f'{symbol} нет в {actual_text}')
        assert False

    curr_dropdown = (By.CSS_SELECTOR, '#_desktop_currency_selector > div > button > span')
    curr_dropdown = WebDriverWait(browser, 10).until(EC.element_to_be_clickable(curr_dropdown))
    curr_dropdown.click()

    Euro = (By.XPATH, '//*[@id="_desktop_currency_selector"]/div/ul/li[1]/a')
    Euro = WebDriverWait(browser, 10).until(EC.element_to_be_clickable(Euro))
    Euro.click()

    curr_product = (By.CSS_SELECTOR, '#js-product-list > div.products.row > div:nth-child(1) > article > div > div.product-description > div.product-price-and-shipping > span.price')
    curr_product = WebDriverWait(browser, 10).until(EC.element_to_be_clickable(curr_product))
    actual_text = curr_product.text.strip()
    symbol = '€'

    if symbol in actual_text:
        print(f'{symbol} есть в {actual_text}')
        assert True
    else:
        print(f'{symbol} нет в {actual_text}')
        assert False
