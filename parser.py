import json
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from time import sleep

options = Options()
options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
options.add_argument('--disable-blink-features=AutomationControlled')
options.add_argument('--start-maximized')
driver = webdriver.Chrome(options=options)
url = 'https://www.rsatu.ru/applicants/programs/'
data = {}
def parse():
    driver.get(url)
    sleep(1)
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    sleep(1)
    items = driver.find_elements(By.CLASS_NAME, 'e-card')
    if not items: return 'Empty'
    for item in items:
        title = item.find_element(By.CLASS_NAME, 'e-card__title').text
        category = item.find_element(By.CLASS_NAME, 'e-card__category').text
        places = item.find_elements(By.CLASS_NAME, 'inline-block')
        edu_type = item.find_element(By.CLASS_NAME, 'e-card__type').text
        try:
            budget_places = places[0].text
        except Exception: budget_places = 'Не указано'
        try:
            paid_places = places[1].text
        except Exception: paid_places = 'Не указано'
        if 'бюджет' in paid_places or 'плат' in budget_places: paid_places, budget_places = budget_places, paid_places
        form = item.find_element(By.CLASS_NAME, 'bg-red').text
        link = item.get_attribute('href')
        #print(f'\n{title}\n{edu_type}\n{category}\n{budget_places}\n{paid_places}\n{link}\n{form}')
        data[title] = {
            'edu-type': edu_type,
            'category': category,
            'budget_places': budget_places,
            'paid_places': paid_places,
            'link': link,
            'form': form
        }
    with open('data.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    return 'Success'
    
if __name__ == '__main__':
    print(parse())