import requests
from bs4 import BeautifulSoup
import pandas as pd


# Fetch the webpage
web = requests.get("https://www.worldometers.info/world-population/population-by-country/")

# Handle character encoding
web.encoding = web.apparent_encoding

# Parse the webpage HTML
soup = BeautifulSoup(web.text, "lxml")

# Find the population table
table = soup.find("table", class_="datatable")

# Extract table headers
table_headers = table.find_all("th", class_="text-center")

header = []

for i in table_headers:
    name = i.text.strip()
    header.append(name)


# Create an empty DataFrame with the extracted headers
df = pd.DataFrame(columns=header)

# Extract all table rows
table_rows = table.find_all("tr")

# Skip the header row and extract data
for i in table_rows[1:]:
    data = i.find_all("td")

    row = [tr.text.strip() for tr in data]

    # Insert rows only if the number of values matches the headers
    if len(row) == len(header):
        l = len(df)
        df.loc[l] = row


# Display the extracted data
print(df.to_string(index=False))

# Save the data to a CSV file
df.to_csv("Countries in the world by population.csv", index=False, encoding="utf-8-sig")
