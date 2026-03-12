# Goodreads Reviews: Scraping and Analysis 


This project scrapes reviews from the Goodreads product pages, filters out non-English reviews, and classifies the sentiment of each review using the Phi3-mini model. I have limited the number of characters when the reviews are getting scraped since it's book reviews, they tend to be very lengthy. And the Phi3-mini model takes quite a big time to process and output a clear answer. The reuslts from the scraping and analyzing are saved into separate text files.

## Features

- *Scraping* : Scrapes reviews from the Goodreads product pages.
- *Review filtering* : Filters non-English reviews using language detection.
- *Sentiment analysis* : Classifies the scraped reviews whether they are positive, negative, or neutral using the phi3-mini model.
- *File output* : Saves the scraped reviews and their sentiments into separate text files.

## Requirements

- Python 3.12
- Selenium for web scraping
- BeautifulSoup for HTML parsing
- langdetect for language detection
Phi3-mini model via Ollama for sentiment analysis

## Setup

### Install Selenium WebDriver:
- **For Safari:**  
  The WebDriver is included with macOS, but you may need to enable the `safaridriver` if you haven’t already.  
- **For Chrome or Firefox:**  
  Install the appropriate drivers and ensure they are in your system's `PATH`.

### Install Ollama:
- Install Ollama and ensure it has the `Phi-3 mini` model available.

## Usage

### 1. Configure urls 
- Create a file called `link.txt` in the root directory of the project.
- List the Goodreads url( one per line) that you wish to scrape reviews from.

### 2. Run the scraper
- Execute the script `goodreads.py` :
```bash
python goodreads.py
```

### 3. Expected output
- This will scrape reviews form the urls provided and filter them for English language.  
- Classify the sentiments for each review.
- Save the reviews and sentiments in their designated files.(`book{x}_reviews.txt`, `{book{x}_sentiment.txt`)

## Code explanation

### GoodreadsScraper class
- This class scrape reviews from the Goodreads url using **Selenium** and **BeautifulSoup**.
- It continuously clicks the "Show more reviews" button until no more are available.

### Filter_and_shoerten_reviews class
- This class filters reviews for English language.
- The scraped reviews are only limited to 200 characters, since the Phi3-mini model otherwise takes a long time to process the reviews.(The reviews are quite lengthy since they are book reviews)

### ReviewProcessor class
- This class processes the scraped reviews by sending them to the Phi3-mini model.
- Sentiments are classified as: positive, negative, neutral.

### Scraper class
- The base class for all scrapers.
- Currently, it is extended by the `GoodreadsScraper` class.

## Visual illustration of the scraped reviews and their sentiments


![Sentiment Analysis Bar Chart](final_proj.png)
