from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from datetime import datetime, timedelta,date
from selenium.webdriver.edge.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import traceback
# from webdriver_manager.microsoft import EdgeChromiumDriverManager
import time 
import os

# CONFIGURATION
contact_name = 'CR-REPORTS'
# contact_name='919092469668'
file_url = "D:/New Projects/Whatsapp-msg2/test.pdf"
file_path = "D:\\copy\\embki\\"
edge_userdata = "C:\\Users\\EDP\\AppData\\Local\\Microsoft\\Edge\\User Data\\Default"

alr_files = set()
def fetch_files():
    try:
        for root, dir, files in os.walk(file_path):
            
            if len(files) > 0 :
                for file in files:
                    if file not in alr_files:
                        print(file)
                        alr_files.add(file)
                        file_url = os.path.join(file_path,file)
                        print(file_url)
                        send_whatsapp(driver,file_url,isSending=True)
            else:
                print('Folder is Empty')
                alr_files.clear()


    except Exception as m:
        print(f'Files Fetch Error : {m}')
  
# SETUP DRIVER
option = webdriver.EdgeOptions()
option.add_argument(f"--user-data-dir={edge_userdata}")
option.add_argument("--headless=new")
driver = webdriver.Edge(service=Service("C:/edgedriver_win64/msedgedriver.exe"),options=option)

# OPEN WHATSAPP WEB
driver.get(f"https://web.whatsapp.com")
print("Opening Whatsapp Web... Please Wait")
time.sleep(10)

isSending = False

def send_whatsapp(driver,file_url,isSending):

    if(isSending !=True):
        return


    wait = WebDriverWait(driver,10)
    
    try:
        # search the group name
        text_box = wait.until(EC.presence_of_element_located((By.XPATH, "//p[@class='selectable-text copyable-text x15bjb6t x1n2onr6']")))
        time.sleep(3)
        text_box.click()
        time.sleep(3)
        text_box.send_keys(contact_name)
        time.sleep(2)
        text_box.send_keys(Keys.ENTER)  
        print(f"searched contact name : {contact_name}")    
        time.sleep(2)

        # click attach icon
        attach_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[@data-icon='plus-rounded']")))
        attach_btn.click()
        print('attach clicked')
        time.sleep(2)

        # upload pdf file
        file_upload = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='file']")))        
        file_upload.send_keys(file_url)
        print('file attached')
        time.sleep(2)

        # click send
        send_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[@data-icon='wds-ic-send-filled']")))
        send_btn.click()
        print('file send clicked')
        time.sleep(2)
        print(f'file send successfully ->{os.path.basename(file_url)}')
        isSending = False

    except Exception as d:
        print(f"whatsapp sending error")
        traceback.print_exc()
        return

while True:

    print('Sent Process Started...')
    fetch_files()
    time.sleep(3)
