from scraper import BookScraper

def main():
    print("Starting Book Scraper...")
    scraper = BookScraper()
    
    # Scrape specific categories
    categories_to_scrape = ['Science', 'Poetry', 'Classics', 'Fiction']
    print(f"\nScraping specific categories: {categories_to_scrape}")
    dfs = scraper.scrape_categories(categories_to_scrape)
    
    for category, df in dfs.items():
        print(f"\nDataFrame for {category}:")
        print(df.head())
    
    # If you still want to scrape everything:
    # scraper.run()
    # scraper.save_to_csv()
    # scraper.save_to_json()
    
    print("\nDone!")

if __name__ == "__main__":
    main()
