from selenium.webdriver.common.by import By

class AuthorizationPageLocators:
    login_field = (By.XPATH, "//input[@name='name']")
    password_field = (By.XPATH, "//input[@name='Пароль']")
    button_auth = (By.XPATH, "//button[contains(text(),'Войти')]")