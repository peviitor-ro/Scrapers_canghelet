# company 3SS
# API: https://www.3ss.tv/careers#open-positions


from A_OO_get_post_soup_update_dec import update_peviitor_api, DEFAULT_HEADERS
from L_00_logo import update_logo
import requests
import uuid
from bs4 import BeautifulSoup


def get_all_jobs():
    """
    ... this func() makes requests
    and collects data from 3SS API.
    """

    response = requests.get(
        "https://www.3ss.tv/careers#open-positions",
        headers=DEFAULT_HEADERS,
        timeout=30,
    )
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "lxml")

    list_of_jobs = []
    jobs = soup.select("div.list-jobs-item.w-dyn-item")

    for job in jobs:
        link_tag = job.select_one("a.link-job-item.w-inline-block[href]")
        title_tag = job.select_one("h3.h3.left")
        if not link_tag or not title_tag:
            continue

        href = link_tag["href"]
        link = href if href.startswith("http") else "https://www.3ss.tv" + href
        title = title_tag.get_text(strip=True)
        locations = job.select("div.caption")
        cities = []
        list_cities = ["BraÈ\x99ov", "Targu MureÈ\x99", "Cluj-Napoca", "Brasov", "Targu-Mures"]

        for city in locations:
            city_name = city.get_text(strip=True)
            if city_name in list_cities:
                cities.append(city_name)

        if "BraÈ\x99ov" in cities:
            cities.remove("BraÈ\x99ov")
            cities.append("Brasov")

        if "Targu MureÈ\x99" in cities:
            cities.remove("Targu MureÈ\x99")
            cities.append("Targu-Mures")

        list_of_jobs.append(
            {
                "job_title": title,
                "company": "3SS",
                "job_link": link,
                "country": "Romania",
                "city": cities,
            }
        )
    return list_of_jobs


@update_peviitor_api
def scrape_and_update_peviitor(company_name, data_list):
    """"
    Update data on pe viitor API!
    """
    return data_list

company_name = "3SS"
data_list = get_all_jobs()
scrape_and_update_peviitor(company_name, data_list)
print(update_logo("3SS", "https://assets-global.website-files.com/5f2bf44086e9ed3d6fc6099d/637a13ae2913f938ce3ede58_3SS%20Logo.svg"))