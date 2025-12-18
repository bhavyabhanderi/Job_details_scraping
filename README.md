# Job Scraper for IIM Jobs

A Python-based web scraper that extracts job listings from [IIM Jobs](https://www.iimjobs.com) based on user-specified criteria and saves the data to Excel and JSON formats.

## Features

- Scrapes job listings from IIM Jobs website
- Filters jobs by designation, location, and experience range
- Saves individual job pages as HTML files
- Exports scraped data to Excel (.xlsx) and JSON formats
- Uses Selenium for browser automation

## Requirements

- Python 3.7+
- Google Chrome browser
- Internet connection

## Installation

1. Clone or download this repository
2. Install required Python packages:

```bash
pip install selenium webdriver-manager parsel openpyxl
```

3. Ensure ChromeDriver is available (included in `chromedriver-win32/` directory)

## Usage

Run the scraper script:

```bash
python js/main.py
```

The script will prompt for:
- Job Title / Designation
- City / Location
- Minimum Experience (years)
- Maximum Experience (years)

## Output

The scraper generates:
- HTML files for each job in the `iimjobs_saved/` directory
- Excel file (`output/jobs.xlsx`) with job details
- JSON file (`output/jobs.json`) with structured job data

## Data Fields

Each job entry includes:
- Title
- Company
- Location
- Experience requirements
- Job URL
- Job description

## Notes

- The scraper uses browser automation, so it may take some time depending on the number of jobs found
- Ensure you have a stable internet connection
- Respect website terms of service and robots.txt

## License

This project is for educational purposes only. Please check IIM Jobs' terms of service before using.
