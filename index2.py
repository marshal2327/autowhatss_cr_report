from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.edge.service import Service
from selenium.common.exceptions import WebDriverException
import threading
import time
import os

# CREDENTIALS
# file_path = "D:\\AXPATTACH\\CHLORO\\"
group_name = "Test-hr"
edge_driver = "D:\\New Projects\\Whatsapp-msg2-new\\inc\\msedgedriver.exe"
thumb_file = "Thumbs.db"
source_path  = "D:\\New Projects\\Whatsapp-msg2-new\\source"
# source_path = "D:\\Whatsapp-msg2-new\\reports"
edge_userdata = "C:\\Users\\Administrator\\AppData\\Local\\Microsoft\\Edge\\User Data\\crreports"
wp_url = "https://web.whatsapp.com/"

alr_files = set()
lock = threading.Lock()

# SETUP DRIVER
option = webdriver.EdgeOptions( )
option.add_argument(f"--user-data-dir={edge_userdata}")
option.add_argument("--profile-directory=crrep_prof1")
option.add_argument("--no-first-run")
option.add_argument("--no-default-browser-check")
option.add_argument("--remote-debugging-port=9223") 
option.add_argument("--disable-features=IsolateOrigins,site-per-process") #STRICT FOR SEPERATE SESSION
# option.add_argument("--headless=new")
# option.add_experimental_option('detach',True)
option.add_argument("--disable-gpu")
option.add_argument("--disable-dev-shm-usage")
# option.add_argument("--start-maximized")
option.add_argument("--log-level=3")    
option.add_argument("--silent")
option.add_experimental_option("excludeSwitches", ["enable-logging"])
# option.add_argument("--no-sandbox")

driver = webdriver.Edge(service=Service(edge_driver), options=option)

# CHECK DRIVER IS ALIVE OR NOT
def ck_driver_alive(driver):

    try:    

        if len(driver.window_handles) == 0:
            print('No Driver is Alive, Opening Whatsapp..')
            driver.get(wp_url)
            time.sleep(5)
        
        if driver.current_url != wp_url:
            print('Opening Whatsapp...')
            driver.get(wp_url)
            time.sleep(5)

    except WebDriverException:
        print("Error Occured, Opening Whatsapp...")
        driver.get(wp_url)
        time.sleep(5)


def send_report2_wp(driver, file, group_name):

    

    wait = WebDriverWait(driver, 10)

    try:

        ck_driver_alive(driver)
        # driver.minimize_window()

        # CLICK NEW CHAT ICON
        # new_chat = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "span[data-icon='new-chat-outline']")))
        # new_chat.click()
        # print('New Chat Clicked')
        # time.sleep(0.5)


        # GET SEARCH BOX 
        search_box = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[aria-label='Search or start a new chat']")))
        search_box.click()

        # CLEAT EXISTING
        search_box.send_keys(Keys.CONTROL,'a')
        search_box.send_keys(Keys.BACKSPACE)
        print('Search Box Cleared')
        time.sleep(0.5)

        search_box.send_keys(group_name)
        time.sleep(0.5)
        search_box.send_keys(Keys.ENTER)
        print(f'{group_name} Chat Selected')
        time.sleep(0.5)

        # GET ATTACH BUTTON
        attach_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "span[data-icon='plus-rounded']")))
        attach_btn.click()
        print('Attach Clicked')
        time.sleep(0.5)

        # ATTACH BUTTON
        doc_btn = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR,"span[class='x19mqsdy']")))
        doc_btn.click()
        time.sleep(1)

        # for w in gw.getAllTitles():
        #    if w.lower() == 'open':
        #        win = gw.getWindowsWithTitle(w)[0]
        #        win.minimize()

        # FILE UPLOAD
        print(file)
        file_upload = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file'][accept='*']")))
        file_upload.send_keys(file)
        # pyautogui.press('esc')
        print('File Attached')
        time.sleep(1)

        # CLICK SEND
        send_btn = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR,"span[data-icon='wds-ic-send-filled']")))
        send_btn.click()
        print('Sent Success')
        time.sleep(1)
        # pyautogui.press('esc')
        return f"{os.path.basename(file)} Successfully Sended."

    except Exception as m:
        raise m

attempt = 1

# FETCHING FILES
def fetching_files():   
    global attempt

    for root, dir, files in os.walk(source_path):

        if len(files) != 0:

            for file in files:
                
                with lock:

                    filepath = os.path.join(root, file)

                    # check file has 0 size then ignore
                    if os.path.getsize(filepath)==0:
                        continue

                    while True:
                        try:
                            if file not in alr_files and file != thumb_file:
                                print(f'Report - > {file}')
                                filename = file
                                file_url = os.path.join(source_path, file)
                                print(file_url)
                                # result = send_report2_wp(driver=driver, file=file_url, group_name=group_name)
                                # print(f"{result}\n")
                                alr_files.add(filename)
                                attempt = 0 
                                break
                            break
                        except Exception as d:
                            print(f'{file} Send Failed, Error : {d}')
                            time.sleep(0.5)
                            attempt+=1
                            print(f"\nRetrying Attempt : {attempt}")
        else:
            print('Folder is Empty')
            alr_files.clear()

while True:
    print('Fetching Reports...')
    fetching_files()
    time.sleep(10)










