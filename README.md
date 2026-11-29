# Country Population Scraper

A Python script that collects country-wise population data from Worldometer and displays it in a structured table using Pandas.

## About the Project

This project uses web scraping to collect population-related information for countries from the Worldometer website. It retrieves the webpage, parses the HTML table, extracts the column names and data, and organizes everything into a Pandas DataFrame.

## Data Collected

The scraper extracts the information available in the population table, including:

- Country
- Population
- Yearly Change
- Net Change
- Density
- Land Area
- Migrants (net)
- Fertility Rate
- Median Age
- Urban Population
- World Share

## Tools and Libraries

- **Python** – Programming language used to build the scraper.
- **Requests** – Fetches webpage content.
- **BeautifulSoup** – Parses HTML and extracts table data.
- **Pandas** – Organizes the extracted information into a DataFrame.
- **lxml** – HTML parser used with BeautifulSoup.

## How It Works

1. Sends a request to the Worldometer population webpage.
2. Retrieves and parses the webpage's HTML.
3. Locates the population table.
4. Extracts the table headers.
5. Collects data from each table row.
6. Checks whether each row contains the same number of values as the headers.
7. Stores the extracted data in a Pandas DataFrame.
8. Displays the data in the terminal.

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/shreyas-pv/country-population-scraper.git
```

### 2. Navigate to the Project Folder

```bash
cd country-population-scraper
```

### 3. Install the Required Libraries

```bash
pip install -r requirements.txt
```

### 4. Run the Script

```bash
python scraper.py
```

## Data Source

[Worldometer – Population by Country](https://www.worldometers.info/world-population/population-by-country/)

The data is collected from the webpage at the time the script is executed.

## Output

The extracted population data is displayed in the terminal as a Pandas DataFrame.

The script also includes an optional CSV export statement that can be uncommented to save the extracted data to a CSV file.

## Note

This scraper relies on the HTML structure of the Worldometer webpage. If the website changes its table structure, the script may need to be updated accordingly.
