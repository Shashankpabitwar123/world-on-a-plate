# The World on a Plate

**An interactive look at where protein comes from across 181 countries and territories.**

India and Pakistan had almost the same daily protein supply in 2024. How different would their plates look? I built this dashboard to compare the mix of foods behind each country's total.

**[Open the live Tableau dashboard](https://public.tableau.com/app/profile/shashank.pabitwar/viz/TheWorldonPlate/TheWorldonaPlate)** · **[Explore the web version](https://shashankpabitwar123.github.io/world-on-a-plate/)** · **[Download the Tableau workbook](https://github.com/Shashankpabitwar123/world-on-a-plate/raw/refs/heads/main/tableau/The_World_on_a_Plate.twbx)**

[![The United States plate showing six sources of protein and their shares](docs/images/tableau-dashboard.jpg)](https://public.tableau.com/app/profile/shashank.pabitwar/viz/TheWorldonPlate/TheWorldonaPlate)

*Select a country, hover over a food to see its story, or select Meat to explore five types of meat.*

## How the project came together

### 1. Start with the food supply

I used 2024 FAO Food Balances from Our World in Data. The figures describe protein available per person before household waste. Individual diets can vary.

### 2. Turn the numbers into a plate

I used Python to prepare the data and JavaScript with HTML Canvas to draw the food. Each food's area represents its share of protein supply. The six groups are plants, dairy, meat, seafood, eggs and other sources. The last group includes the difference between the reported total and the five named groups, including rounding.

### 3. Compare countries

India averaged **74.83 g** of protein per person per day and Pakistan **75.29 g**. Plants provided **71.9%** in India and **55.1%** in Pakistan. Dairy made up **17.1%** in India and **27.1%** in Pakistan.

[![India and Pakistan side by side with a difference of 0.46 grams per person per day](docs/images/compare.jpg)](https://shashankpabitwar123.github.io/world-on-a-plate/)

## How it runs

The [Tableau Public workbook](tableau/The_World_on_a_Plate.twbx) embeds the [interactive page](index.html) hosted on GitHub Pages. The country controls, charts and animations run in the browser. The workbook needs internet access. To run the dashboard locally, download and open `index.html`.

## Data and checks

- [Daily protein supply](data/processed/protein-2024.csv) in grams per person. Sources include [total protein](https://ourworldindata.org/grapher/daily-per-capita-protein-supply) and [protein by food group](https://ourworldindata.org/grapher/per-capita-sources-of-protein).
- [Annual meat supply](data/processed/meat-2024.csv) in kilograms of meat per person, with national production in tonnes. Sources include [supply by type](https://ourworldindata.org/grapher/per-capita-meat-consumption-by-type-kilograms-per-year), [total supply](https://ourworldindata.org/grapher/meat-supply-per-person) and [production](https://ourworldindata.org/grapher/meat-production-tonnes). Blank values indicate missing data.

Run `python3 scripts/validate.py` to check both tables against the dashboard and reproduce the country figures. Each file includes a separate World row.

The mosaic design was inspired by [Yamacho's Meet Sashimi](https://public.tableau.com/app/profile/yamacho/viz/meetsashimi/meatsashimi).
