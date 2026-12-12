from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import helpers


class UrbanRoutesPage:
    # Localizadores
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')
    call_taxi_button = (By.XPATH, '//button[contains(text(), "Chamar um táxi")]')
    comfort_tariff = (By.XPATH, '//div[contains(@class, "tcard")][.//div[text()="Comfort"]]')

    # Telefone
    phone_button = (By.CLASS_NAME, 'np-button')
    phone_input = (By.ID, 'phone')
    next_button = (By.XPATH, '//button[text()="Próximo"]')
    code_input = (By.ID, 'code')
    confirm_code_button = (By.XPATH, '//button[text()="Confirmar"]')

    # Cartão de crédito
    payment_method_button = (By.CLASS_NAME, 'pp-button')
    add_card_button = (By.XPATH, '//div[contains(@class, "pp-row")][.//div[text()="Adicionar cartão"]]')
    card_number_input = (By.ID, 'number')
    card_code_input = (By.XPATH, '//div[@class="card-code-input"]/input[@id="code"]')
    link_card_button = (By.XPATH, '//button[text()="Adicionar"]')
    close_payment_modal = (By.XPATH, '//div[@class="payment-picker open"]//button[@class="close-button section-close"]')

    # Comentário e Extras
    comment_input = (By.ID, 'comment')
    blanket_switch = (By.XPATH, '(//div[@class="r-sw"]//span[@class="slider round"])[1]')
    blanket_checkbox = (By.XPATH, '(//div[@class="r-sw"]//input[@class="switch-input"])[1]')
    ice_cream_plus = (By.XPATH, '(//div[@class="r-counter"]//div[@class="counter-plus"])[1]')
    ice_cream_value = (By.XPATH, '(//div[@class="r-counter"]//div[@class="counter-value"])[1]')

    # Pedir táxi e Modal de busca
    order_button = (By.CLASS_NAME, 'smart-button')
    order_modal = (By.CLASS_NAME, 'order-body')

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def set_route(self, address_from, address_to):
        self.wait.until(EC.visibility_of_element_located(self.from_field)).send_keys(address_from)
        self.wait.until(EC.visibility_of_element_located(self.to_field)).send_keys(address_to)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    def select_comfort_tariff(self):
        self.wait.until(EC.element_to_be_clickable(self.call_taxi_button)).click()
        comfort = self.wait.until(EC.presence_of_element_located(self.comfort_tariff))
        if "active" not in comfort.get_attribute("class"):
            self.driver.execute_script("arguments[0].click();", comfort)

    def is_comfort_selected(self):
        return "active" in self.driver.find_element(*self.comfort_tariff).get_attribute("class")

    def set_phone(self, phone_number):
        self.wait.until(EC.element_to_be_clickable(self.phone_button)).click()
        self.wait.until(EC.visibility_of_element_located(self.phone_input)).send_keys(phone_number)
        self.driver.find_element(*self.next_button).click()
        code = helpers.retrieve_phone_code(self.driver)
        self.wait.until(EC.visibility_of_element_located(self.code_input)).send_keys(code)
        self.driver.find_element(*self.confirm_code_button).click()

    def get_phone(self):
        return self.driver.find_element(*self.phone_button).text

    def add_credit_card(self, card_number, card_code):
        self.wait.until(EC.element_to_be_clickable(self.payment_method_button)).click()
        self.wait.until(EC.element_to_be_clickable(self.add_card_button)).click()
        self.wait.until(EC.visibility_of_element_located(self.card_number_input)).send_keys(card_number)
        cvv = self.driver.find_element(*self.card_code_input)
        cvv.send_keys(card_code)
        cvv.send_keys(Keys.TAB)
        self.wait.until(EC.element_to_be_clickable(self.link_card_button)).click()
        self.wait.until(EC.element_to_be_clickable(self.close_payment_modal)).click()

    def get_payment_method(self):
        return self.driver.find_element(*self.payment_method_button).text

    def set_comment(self, message):
        self.wait.until(EC.visibility_of_element_located(self.comment_input)).send_keys(message)

    def get_comment(self):
        return self.driver.find_element(*self.comment_input).get_property('value')

    def click_blanket_and_handkerchiefs(self):
        switch = self.wait.until(EC.presence_of_element_located(self.blanket_switch))
        self.driver.execute_script("arguments[0].click();", switch)

    def is_blanket_selected(self):
        return self.driver.find_element(*self.blanket_checkbox).is_selected()

    def add_two_ice_creams(self):
        plus_btn = self.wait.until(EC.presence_of_element_located(self.ice_cream_plus))
        for _ in range(2):
            self.driver.execute_script("arguments[0].click();", plus_btn)


    def get_ice_cream_count(self):
        return self.driver.find_element(*self.ice_cream_value).text

    def order_taxi(self):
        self.wait.until(EC.element_to_be_clickable(self.order_button)).click()

    def is_order_modal_displayed(self):
        return self.wait.until(EC.visibility_of_element_located(self.order_modal)).is_displayed()
