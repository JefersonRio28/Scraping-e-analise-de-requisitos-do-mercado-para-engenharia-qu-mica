import re
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import pandas as pd
import time
import random

def search_ChemicalEng_pos_br(search_term="Engenheiro Quimico", region="Brasil", pages=5):
    """
    Scrapes job listings from Indeed Brazil using Playwright to handle dynamic HTML rendering.
    
    Parameters:
    - search_term (str): Job role to search for.
    - region (str): Geographic region for the search.
    - pages (int): Number of pagination pages to crawl.
    
    Returns:
    - list: List of dictionaries containing scraped job details.
    """
    positions = []
    #Target domain set to Indeed Brazil
    base_url = "https://br.indeed.com"

    print(f"Starting search for '{search_term}' in the {region} region...")

    #Initialize Playwright sync context
    with sync_playwright() as p:
        #Launch headless Chromium browser
        browser = p.chromium.launch(headless=True)
        #Set realistic user-agent and Brazilian locale to mitigate scraping blocks
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
            locale="pt-BR"
        )
        page = context.new_page()

        #Iterate over pagination (Indeed increments start parameter by 10 per page)
        for page_num in range(0, pages * 10, 10):
            url = f"{base_url}/jobs?q={search_term.replace(' ', '+')}&l={region.replace(' ', '+')}&start={page_num}"

            try:
                #Navigate to URL and wait until DOM content is fully loaded
                response = page.goto(url, wait_until="domcontentloaded", timeout=30000)

                #Stop crawling if the server responds with a non-200 status code
                if response and response.status != 200:
                    print(f"Page {page_num // 10 + 1} returned status {response.status}. Interrupted.")
                    break

                #Random sleep interval to simulate human behavior and avoid rate limits
                time.sleep(random.uniform(2, 4))

                #Parse rendered page HTML with BeautifulSoup
                soup = BeautifulSoup(page.content(), "html.parser")

                #Flexible card container selection using regex to support layout updates
                job_cards = (
                    soup.find_all("div", class_=re.compile(r"job_seen_beacon|result|jobCard", re.I)) or
                    soup.find_all("td", class_=re.compile(r"resultContent", re.I))
                )

                #Extract details from each job card container
                for card in job_cards:
                    #Extraction for job title
                    title_elem = (
                        card.find("h2") or 
                        card.find("a", class_=re.compile(r"job", re.I)) or 
                        card.find("span", id=re.compile(r"job", re.I))
                    )
                    
                    #Company extraction
                    company_elem = (
                        card.find("span", {"data-testid": "company-name"}) or 
                        card.find("span", class_=re.compile(r"company", re.I))
                    )
                    
                    #Location extraction
                    location_elem = (
                        card.find("div", {"data-testid": "text-location"}) or 
                        card.find("div", class_=re.compile(r"location", re.I))
                    )

                    #Capture full text content of the card to guarantee non-empty data
                    full_text = card.get_text(separator=" ", strip=True)

                    title_text = title_elem.text.strip() if title_elem else search_term
                    company_text = company_elem.text.strip() if company_elem else "Empresa Oculta"
                    location_text = location_elem.text.strip() if location_elem else region

                    #Append structured job object
                    positions.append({
                        "title": title_text,
                        "company": company_text,
                        "location":location_text,
                        "search_term":search_term,
                        "summary_description": full_text
                    })

                print(f"Page {page_num // 10 + 1} processed ({len(job_cards)} positions found).")

            except Exception as e:
                print(f"Error processing page {page_num // 10 + 1}: {e}")
                break

        #Close browser instance
        browser.close()

    return positions

if __name__ == "__main__":
    #Define target search terms in Brazilian Chemical Engineering job market
    job_titles = ["Engenheiro Quimico", "Engenheiro de Processos", "Engenheiro de Simulacao"]

    all_positions = []
    for job_title in job_titles:
        ans = search_ChemicalEng_pos_br(search_term=job_title, region="Brasil", pages=5)
        all_positions.extend(ans)

    #Convert results list to Pandas DataFrame
    df = pd.DataFrame(all_positions)
    #Remove duplicates based on title, company, and location
    df = df.drop_duplicates(subset=["title", "company", "location"])

    #Save cleaned dataset to CSV
    df.to_csv("ChemEng_positions_br.csv", index=False, encoding="utf-8-sig")
    print(f"\n Scrap concluded! {len(df)} positions were saved in 'ChemEng_positions_br.csv'")