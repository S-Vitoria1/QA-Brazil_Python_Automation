import data
import helpers
from selenium import webdriver
from selenium.webdriver import DesiredCapabilities
from pages import UrbanRoutesPage

class TestUrbanRoutes:
      driver = None

      @classmethod
      def setup_class(cls):
            # não modifique, pois precisamos do registro adicional habilitado para recuperar o código de confirmação do telefone
            capabilities = DesiredCapabilities.CHROME
            capabilities["goog:loggingPrefs"] = {'performance': 'ALL'}
            cls.driver = webdriver.Chrome()

            if helpers.is_url_reachable(data.URBAN_ROUTES_URL):
                  print("Conectado ao servidor Urban Routes")
            else:
                  print("Não foi possível conectar ao Urban Routes. Verifique se o servidor está ligado.")

      def test_set_route(self):
            self.driver.get(data.URBAN_ROUTES_URL)
            routes_page = UrbanRoutesPage(self.driver)
            routes_page.set_route(data.ADDRESS_FROM, data.ADDRESS_TO)
            assert routes_page.get_from() == data.ADDRESS_FROM
            assert routes_page.get_to() == data.ADDRESS_TO

      def test_select_plan(self):
            routes_page = UrbanRoutesPage(self.driver)
            routes_page.select_comfort_tariff()
            assert routes_page.is_comfort_selected()

      def test_fill_phone_number(self):
            routes_page = UrbanRoutesPage(self.driver)
            routes_page.set_phone(data.PHONE_NUMBER)
            assert routes_page.get_phone() == data.PHONE_NUMBER

      def test_fill_card(self):
            routes_page = UrbanRoutesPage(self.driver)
            routes_page.add_credit_card(data.CARD_NUMBER, data.CARD_CODE)
            assert 'Cartão' in routes_page.get_payment_method()

      def test_comment_for_driver(self):
            routes_page = UrbanRoutesPage(self.driver)
            routes_page.set_comment(data.MESSAGE_FOR_DRIVER)
            assert routes_page.get_comment() == data.MESSAGE_FOR_DRIVER

      def test_order_blanket_and_handkerchiefs(self):
            routes_page = UrbanRoutesPage(self.driver)
            routes_page.click_blanket_and_handkerchiefs()
            assert routes_page.is_blanket_selected()

      def test_order_2_ice_creams(self):
            routes_page = UrbanRoutesPage(self.driver)
            routes_page.add_two_ice_creams()
            assert routes_page.get_ice_cream_count() == '2'

      def test_car_search_model_appears(self):
            routes_page = UrbanRoutesPage(self.driver)
            routes_page.order_taxi()
            assert routes_page.is_order_modal_displayed()

      @classmethod
      def teardown_class(cls):
            cls.driver.quit()
