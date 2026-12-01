# company: intech
# API: https://www.in-tech.com/en/career/jobs?country=all&location=bukarest&entryType=all&category=all&type=all&remote=all&search=


from A_OO_get_post_soup_update_dec import update_peviitor_api, DEFAULT_HEADERS
from L_00_logo import update_logo
import re
import requests
import unicodedata
from bs4 import BeautifulSoup
from _county import get_county

CAREER_URLS = (
    'https://www.in-tech.com/en/career/jobs',
    'https://in-tech.com/karriere/jobs',
)

ROMANIAN_CITIES = {
    'brasov': 'Brasov',
    'bucuresti': 'Bucuresti',
    'bucharest': 'Bucuresti',
    'bukarest': 'Bucuresti',
    'sibiu': 'Sibiu',
}


def normalize(text):
    decomposed = unicodedata.normalize('NFKD', text.lower())
    return ''.join(char for char in decomposed if not unicodedata.combining(char))


def get_all_jobs():
    """
    ... this func() makes requests
    and collects data from intech API.
    """

    list_of_jobs = []
    seen_links = set()

    for url in CAREER_URLS:
        response = requests.get(url, headers=DEFAULT_HEADERS, timeout=30)
        soup = BeautifulSoup(response.text, 'lxml')

        jobs = soup.find_all(
            'div', class_='mt-0.5 bg-white px-standard-s py-standard-xs sm:px-standard-m sm:py-standard-s')

        for job in jobs:
            link_tag = job.find('a', href=True)
            if link_tag is None:
                continue

            href = link_tag['href']
            link = href if href.startswith('http') else 'https://www.in-tech.com' + href
            if 'jobs/' not in link or link in seen_links:
                continue

            title = link_tag.get_text(strip=True)
            if not title:
                continue

            cities = []
            locations = (job.get('data-location') or '').split(',')
            job_text = normalize(job.get_text(' ', strip=True))
            for city in locations:
                canonical_city = ROMANIAN_CITIES.get(normalize(city.strip()))
                if canonical_city and canonical_city not in cities:
                    cities.append(canonical_city)
            for city_key, canonical_city in ROMANIAN_CITIES.items():
                if re.search(r'\b' + re.escape(city_key) + r'\b', job_text) and canonical_city not in cities:
                    cities.append(canonical_city)

            if not cities and 'romania' in normalize(job.get('data-country') or ''):
                cities.append('Bucuresti')

            if cities:
                seen_links.add(link)
                list_of_jobs.append({
                    "job_title": title,
                    "company": "intech",
                    "job_link": link,
                    "country": "Romania",
                    "city": cities,
                    "county": [get_county(city) for city in cities]
                })

    return list_of_jobs


@update_peviitor_api
def scrape_and_update_peviitor(company_name, data_list):
    """"
        Update data on pe viitor API!
    """
    return data_list


company_name = "intech"
data_list = get_all_jobs()
scrape_and_update_peviitor(company_name, data_list)
print(update_logo("intech",
      "https://imgcdn.bestjobs.eu/cdn/el/plain/employer_logo/58a5c5db02dee.png"))
