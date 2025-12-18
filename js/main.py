import time
import os
import random
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from parsel import Selector
from openpyxl import Workbook
import json

designation = input("Enter Job Title / Designation: ").strip()
location = input("Enter City / Location: ").strip()
min_exp = input("Enter Minimum Experience (years): ").strip()
max_exp = input("Enter Maximum Experience (years): ").strip()

jobs = []

designation_slug = designation.lower().replace(" ", "-")
location_slug = location.replace(" ", "+")

search_url = (
    f"https://www.iimjobs.com/search/{designation_slug}-jobs"
    f"?loc={location_slug}&minexp={min_exp}&maxexp={max_exp}"
)

print("\nSearching URL:")
print(search_url)

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
options.add_argument("--disable-notifications")
options.add_argument("--disable-blink-features=AutomationControlled")

driver = webdriver.Chrome(
    service=Service("chromedriver-win32/chromedriver.exe"),
    options=options
)

driver.get(search_url)
time.sleep(5)

last_height = driver.execute_script("return document.body.scrollHeight")

while True:
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(random.uniform(2, 4))
    new_height = driver.execute_script("return document.body.scrollHeight")
    if new_height == last_height:
        break
    last_height = new_height

job_links = driver.find_elements(
    By.XPATH,
    '//div[contains(@class,"joblist-card")]//a[contains(@href,"/j/")]'
)

print(f"\nFound {len(job_links)} job links")

os.makedirs("iimjobs_saved", exist_ok=True)

for idx, link in enumerate(job_links, start=1):
    print(f"\n[{idx}/{len(job_links)}] Opening job")

    driver.execute_script("arguments[0].scrollIntoView(true);", link)
    time.sleep(1)

    current_windows = driver.window_handles
    driver.execute_script("arguments[0].click();", link)
    time.sleep(3)

    new_windows = driver.window_handles

    if len(new_windows) > len(current_windows):
        driver.switch_to.window(new_windows[-1])

    sel = Selector(text=driver.page_source)

    loc = sel.xpath(
        '//div[contains(@class,"MuiBox-root")]/span[contains(@class,"MuiTypography-subtitle3 mui-style-1e9akyj")]//a//text()'
    ).getall()
    clean_loc = " ".join(v.strip() for v in loc)

    des = sel.xpath(
        '//div[contains(@class,"MuiBox-root mui-style-u468ja")]//p//text()'
    ).getall()
    clean_des = " ".join(d.strip() for d in des)

    job_data = {
        "url": driver.current_url,
        "title": sel.xpath('//h1//text()').get(default="").strip(),
        "company": sel.xpath(
            '//span[contains(@class,"MuiTypography-subtitle3")][1]//text()'
        ).get(default="").strip(),
        "location": clean_loc,
        "experience": sel.xpath(
            '//div[contains(@class,"MuiBox-root")]//img/following-sibling::span[contains(@class,"MuiTypography-subtitle3 mui-style-1e9akyj")]/text()'
        ).get(default="").strip(),
        "description": clean_des
    }

    html_path = f"iimjobs_saved/job_{idx}.html"
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(driver.page_source)

    jobs.append(job_data)

    print(f"Saved job {idx}")

    if len(new_windows) > len(current_windows):
        driver.close()
        driver.switch_to.window(current_windows[0])

driver.quit()
print("\nAll jobs scraped successfully!")

os.makedirs("output", exist_ok=True)
excel_path = "output/jobs.xlsx"

wb = Workbook()
ws = wb.active
ws.title = "Jobs"

# Header
ws.append([
    "Title",
    "Company",
    "Location",
    "Experience",
    "URL",
    "Description"
])

for job in jobs:
    ws.append([
        job.get("title", ""),
        job.get("company", ""),
        job.get("location", ""),
        job.get("experience", ""),
        job.get("url", ""),
        job.get("description", "")
    ])
wb.save(excel_path)

print(f"✅ Excel file created successfully at: {excel_path}")

json_path = "output/jobs.json"
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(jobs, f, indent=4, default=str)

print(f"✅ JSON file created successfully at: {json_path}")
