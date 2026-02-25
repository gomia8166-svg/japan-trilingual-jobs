import requests
from bs4 import BeautifulSoup
import datetime

KEYWORDS = [
    "English Japanese Chinese",
    "英語 日本語 中国語",
    "Tourism English Japanese Chinese",
    "Customer Service English Japanese Chinese",
    "International Relations English Japanese Chinese"
]

BASE_URL = "https://jp.indeed.com/jobs"

def fetch(term):
    params = {"q": term, "l": "Japan"}
    headers = {"User-Agent": "Mozilla/5.0"}
    r = requests.get(BASE_URL, params=params, headers=headers)
    return r.text

def parse(html):
    soup = BeautifulSoup(html, "html.parser")
    jobs = []
    cards = soup.find_all("a")
    for card in cards:
        if "href" in card.attrs and "/rc/clk" in card["href"]:
            title = card.text.strip()
            if len(title) > 5:
                jobs.append({
                    "title": title,
                    "link": "https://jp.indeed.com" + card["href"]
                })
    return jobs

all_jobs = []

for k in KEYWORDS:
    html = fetch(k)
    all_jobs.extend(parse(html))

unique = {job["link"]: job for job in all_jobs}.values()

today = datetime.date.today()

html_output = f"<h1>Trilingual Jobs in Japan</h1><p>Updated: {today}</p><ul>"

for job in unique:
    html_output += f'<li><a href="{job["link"]}" target="_blank">{job["title"]}</a></li>'

html_output += "</ul>"

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_output)
