import os
import random
import string
import time

import requests
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

chrome_options = Options()
chrome_options.add_experimental_option("detach", True)
chrome_options.add_argument("--incognito")
chrome_options.add_argument('--no-sandbox')
chrome_options.add_argument('--headless')
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
API_KEY = str(input('Type your API KEY. GET API KEY HERE: https://chothuesimcode.com/account/login '))


def get_phone_number():
    API_VALUE = 'https://chothuesimcode.com/api?act=number&apik={}&appId=1005&prefix=097'.format(API_KEY)
    response = requests.get(API_VALUE).json()
    if (response['ResponseCode'] == 0):
        return response['Result']['Id'], response['Result']['Number']


def get_code(id):
    API_VALUE = 'https://chothuesimcode.com/api?act=code&apik={0}&id={1}'.format(API_KEY, id)
    response = requests.get(API_VALUE).json()
    if (response['ResponseCode'] == 0):
        return response['Result']['Code']
    else:
        time.sleep(2)
        return get_code(id)

def create_user_data():
    """Creates random user data for account registration."""
    last_name = random.choice(open('names.txt').read().splitlines())
    first_name = random.choice(open('names.txt').read().splitlines())
    user_name = (last_name + first_name[0:3] + str(random.randint(1000, 999999))).lower()
    password = ''.join(random.choice(string.ascii_lowercase) for i in range(10)) + str(random.randint(999, 9999))
    return last_name, first_name, user_name, password

def reg_account():
    """Registers a new Google account."""
    try:
        # create data
        REG_LINK = 'https://accounts.google.com/signup/v2/webcreateaccount?flowName=GlifWebSignIn&flowEntry=SignUp'
        driver.get(REG_LINK)
        last_name, first_name, user_name, password = create_user_data()
        print(password)
        print(user_name)

        wait = WebDriverWait(driver, 10)
    # Step 1: Fill in the user's name, desired username, and password
        wait.until(EC.presence_of_element_located((By.NAME, "lastName"))).send_keys(last_name)
        wait.until(EC.presence_of_element_located((By.NAME, "firstName"))).send_keys(first_name)
        wait.until(EC.presence_of_element_located((By.NAME, "Username"))).send_keys(user_name)
        wait.until(EC.presence_of_element_located((By.NAME, "Passwd"))).send_keys(password)
        wait.until(EC.presence_of_element_located((By.NAME, "ConfirmPasswd"))).send_keys(password)
        driver.find_element(by=By.XPATH, value='//*[@id="accountDetailsNext"]/div/button/span').click()

        # Step 2: Fill in the phone number for verification
        phone_number = list(get_phone_number())
        print(phone_number)

        wait.until(EC.presence_of_element_located((By.ID, "phoneNumberId"))).send_keys(phone_number[1])
        driver.find_element(by=By.XPATH,
                            value='//*[@id="view_container"]/div/div/div[2]/div/div[2]/div/div[1]/div/div/button/span').click()

        # Step 3: Enter the verification code received via SMS
        code = get_code(phone_number[0])
        print('code:', code)
        wait.until(EC.presence_of_element_located((By.ID, "code"))).send_keys(code)
        driver.find_element(by=By.XPATH,
                            value='//*[@id="view_container"]/div/div/div[2]/div/div[2]/div/div[1]/div/div/button/span').click()

        # Step 4: Fill in the user's birthdate and gender
        wait.until(EC.presence_of_element_located((By.ID, "day"))).send_keys(random.randint(1, 29))
        select = Select(driver.find_element(by=By.ID,
                                            value='month'))
        select.select_by_value(str(random.randint(1, 12)))
        wait.until(EC.presence_of_element_located((By.ID, "year"))).send_keys(random.randint(1970, 1999))
        select = Select(driver.find_element(by=By.ID,
                                            value='gender'))
        select.select_by_value(str(random.randint(1, 2)))
        driver.find_element(by=By.XPATH,
                            value='//*[@id="view_container"]/div/div/div[2]/div/div[2]/div/div[1]/div/div/button/span').click()

        # Step 5: Agree to the terms of service
        wait.until(EC.element_to_be_clickable((By.XPATH,
                            '//*[@id="view_container"]/div/div/div[2]/div/div[2]/div/div[1]/div/div/button/span'))).click()
        wait.until(EC.element_to_be_clickable((By.XPATH,
                            '/html/body/div[1]/div[1]/div[2]/div[1]/div[2]/div/div/div[2]/div/div[2]/div[2]/div[1]/div/div/button/span'))).click()
        wait.until(EC.element_to_be_clickable((By.XPATH,
                            '//*[@id="view_container"]/div/div/div[2]/div/div[2]/div/div[1]/div/div/button/span'))).click()

        # Step 6: Save the account information to a file
        file_object = open('account.txt', 'a')
        acc_in4 = str('\n' + user_name + '@gmail.com' + '\t' + password + '\t' + phone_number[1] + '\t')
        file_object.write(acc_in4)
        print(acc_in4)
    except Exception as e:
        print(f"An error occurred: {e}")
if __name__ == '__main__':

    number_account = int(input('Number of account: '))
    for i in range(number_account):
        reg_account()
   
