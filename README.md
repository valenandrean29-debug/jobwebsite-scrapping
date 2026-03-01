# Project for BI Analyst

A Python-based data project for scraping job listings and performing initial exploratory data analysis (EDA). This project demonstrates the workflow of data collection, storage, and preliminary investigation.

## Project Overview

This project scrapes job advertisements from a "Fake Jobs" website and stores the results in a CSV file. It then uses Python's data analysis libraries to summarize the collected data.

### Features

- **Web Scraping**: Extracts job title, company name, location, and application links.
- **Data Export**: Saves scraped data into `hasil_scrapping.csv`.
- **EDA**: Provides basic statistics and checks for missing values in the dataset.

## Project Structure

```text
project for bi analyst/
├── Env/                # Virtual environment
├── scrapping.py        # Script for web scraping
├── eda.py              # Script for exploratory data analysis
├── hasil_scrapping.csv # Output data from the scraper
└── README.md           # Project documentation
```

## Getting Started

### Prerequisites

- Python 3.x
- `pip` (Python package installer)

### Installation

1. Navigate to the project directory:
   ```bash
   cd "project for bi analyst"
   ```
2. Install the required libraries:
   ```bash
   pip install requests pandas beautifulsoup4
   ```

## Usage

### 1. Data Scraping
Run the scraper to collect the latest job data:
```bash
python scrapping.py
```
This will generate or update `hasil_scrapping.csv`.

### 2. Exploratory Data Analysis
Run the EDA script to view a summary of the data:
```bash
python eda.py
```

## Data Source
The project uses the [Real Python Fake Jobs](https://realpython.github.io/fake-jobs/) static site as its data source.

## Project Page URL
https://roadmap.sh/projects/job-listings-scraper


