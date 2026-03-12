from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
from langdetect import detect
import subprocess
import time
import random

class Scraper:
    def scrape_reviews(self, driver, url):
        raise NotImplementedError("Subclasses must override this method!")

class GoodreadsScraper:
    def scrape_reviews(self, driver, url):
        driver.get(url)
        reviews = []

        time.sleep(random.uniform(5, 7))  # Allow the page to load

        while True:  # Loop to keep loading reviews until no more are available
            # Parse the page source
            soup = BeautifulSoup(driver.page_source, 'html.parser')

            # Extract reviews
            page_reviews = [rev.get_text(strip=True) for rev in soup.find_all(
                'div', {'class': 'TruncatedContent__text TruncatedContent__text--large'})]
            #print(f"DEBUG: Extracted {len(page_reviews)} reviews from this page.")
            
            # Filtered reviews
            filtered_reviews = self.filter_and_shorten_reviews(page_reviews)
            reviews.extend(filtered_reviews)

            # Try clicking the "Show more reviews" button
            try:
                next_button = WebDriverWait(driver, 20).until(
                    EC.element_to_be_clickable((By.XPATH, '//button[.//span[@data-testid="loadMore"]]'))
                )
                #print("DEBUG: Found the 'Show more reviews' button.")

                # Scroll into view if necessary
                driver.execute_script("arguments[0].scrollIntoView(true);", next_button)
                time.sleep(1)  # Allow time for loading

                # Try clicking the button
                driver.execute_script("arguments[0].click();", next_button)
                print("DEBUG: Clicked the 'Show more reviews' button.")

                # Wait for new reviews to load
                WebDriverWait(driver, 20).until(
                    lambda d: len(d.find_elements(By.CSS_SELECTOR, '.TruncatedContent__text.TruncatedContent__text--large')) > len(reviews)
                )
                #print("DEBUG: New reviews have loaded.")
            except Exception as e:
                print(f"End of reviews: {e}")
                break


        return reviews

    def filter_and_shorten_reviews(self, reviews):
        filtered_reviews = []
        for review in reviews:
            try:
                if detect(review) == 'en':  # Keep only English reviews
                    shortened_review = review[:200]  # Shorten to 200 characters
                    filtered_reviews.append(shortened_review)
            except Exception as e:
                print(f"Language detection failed for review: {review[:50]}... Error: {e}") #Gives errors if any other language, emoji, or pictures are encountered.
        return filtered_reviews


class ReviewProcessor:
    def __init__(self, model="phi3:mini"):
        self.model = model
    
    #Try the model
    def query_phi3(self, prompt):
        command = ["ollama", "run", self.model]
        result = subprocess.run(command, input=prompt, capture_output=True, text=True)
        #print(f"DEBUG: Running model with prompt: {prompt}")
        print(f"DEBUG: Command output: {result.stdout}")
        print(f"DEBUG: Command error output: {result.stderr}")
        return result.stdout.strip()
    
    #Getting the sentiments after analysis
    def analyze_reviews(self, reviews):
        sentiments = []
        for review in reviews:
            prompt = f"Classify the sentiment of the following review as: a.positive, b.negative, or c.neutral. Please reply ONLY with the letter, no other explainations: \"{review}\""
            response = self.query_phi3(prompt)
            sentiment = response.strip().lower()  
            sentiments.append(sentiment)
        return sentiments


def main():
    # Initialize the scraper and processor
    scraper = GoodreadsScraper()
    processor = ReviewProcessor()

    # Setup Selenium WebDriver
    driver = webdriver.Safari()

    # Read URLs from the file
    with open('link.txt', 'r') as file:
        urls = file.readlines()

    book_counter = 1 
    for url in urls:
        url = url.strip()
        if url:
            try:
                version = f"book{book_counter}"
                book_counter += 1  

                # Scrape reviews
                reviews = scraper.scrape_reviews(driver, url)
                review_file = f'{version}_reviews.txt'
                with open(review_file, 'w') as f:
                    for review in reviews:
                        f.write(review + '\n')

                print(f"Successfully scraped and filtered reviews for: {version}")

                # Analyze sentiments for preprocessed reviews
                sentiments = processor.analyze_reviews(reviews)
                sentiment_file = f'{version}_sentiments.txt'
                with open(sentiment_file, 'w') as f:
                    for sentiment in sentiments:
                        f.write(sentiment + '\n')

                print(f"Successfully processed sentiments for: {version}")
            except Exception as e:
                print(f"Error processing {url}: {e}")

    driver.quit()

if __name__ == "__main__":
    main()
