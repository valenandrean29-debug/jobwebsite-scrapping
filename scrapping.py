import requests
import pandas as pd
from bs4 import BeautifulSoup  
url  = "https://realpython.github.io/fake-jobs/"
page = requests.get(url)
soup = BeautifulSoup(page.content, "html.parser")
title = soup.find_all("h2", class_="title is-5")
company = soup.find_all("h3", class_="subtitle is-6 company")
location = soup.find_all("p", class_="location")
detail_url = soup.find_all("a", text="Apply")
hasil_akhir = []
for i in range(len(title)):
    data_temp = {
        "title": title[i].text.strip(),
        "company": company[i].text.strip(),
        "location": location[i].text.strip(),
        "detail_url": detail_url[i]["href"]
    }
    hasil_akhir.append(data_temp)

df = pd.DataFrame(hasil_akhir)
df.to_csv("hasil_scrapping.csv", index=False)


