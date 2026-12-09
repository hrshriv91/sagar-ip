# Analysis of Vehicle Pollution in India

**CBSE Class 12 Informatics Practices (065)** · Project and viva guide

## Aim

Use Pandas to compare registered vehicle counts, electric vehicle (EV) share and air quality across six Indian cities from 2022 to 2024. Use Matplotlib to show changes over time and compare cities.

## Project files and setup

| File | Purpose |
| --- | --- |
| `vehicle_pollution_india.csv` | Input dataset with 18 records, one per city and year. |
| `vehicle_pollution_india_expanded.csv` | Larger sample with 60 records covering 12 cities from 2021 to 2025. |
| `vehicle_pollution.py` | Reads the CSV and runs the analysis and chart menu. |
| `thank_you.gif` | Preview of the animated closing screen. |
| `city_summary.csv` | Created by option 8. Contains one row per city with mean measurements. |
| `aqi_trend.png`, `ev_share_2024.png`, `average_aqi_by_city.png` | Examples of the files created when you answer `y` at a chart's save prompt. |

Keep the Python script and input CSV in the same folder. Open a terminal in that folder and run the commands below. The first command installs the two libraries. Run it once if you need them.

```text
python -m pip install pandas matplotlib
python vehicle_pollution.py
```

To run the menu with the expanded CSV from the same folder, use this command.

```text
python -c "from vehicle_pollution import main; main('vehicle_pollution_india_expanded.csv')"
```

Close the chart window to return to the menu. Saved files appear in the same folder. Saving a file again with the same name replaces the previous copy.

Choose `0. Thank you!` to play a short Matplotlib animation before the program closes.

## Dataset

The values were created for this project as realistic classroom examples. The original sample covers Delhi, Mumbai, Bengaluru, Kolkata, Chennai and Pune. The expanded sample adds Ahmedabad, Bhubaneswar, Guwahati, Hyderabad, Jaipur and Lucknow. It includes one record per city per year from 2021 to 2025.

| Column | Meaning |
| --- | --- |
| `City`, `State`, `Year` | City, its state or territory, and calendar year. |
| `Vehicle_Count_Lakhs` | Total registered vehicles in lakhs. One lakh equals 100,000 vehicles. |
| `EV_Share_Percent` | Electric vehicles as a percentage of all registered vehicles. |
| `PM2_5`, `PM10` | Illustrative annual mean concentrations of airborne particles up to 2.5 µm and 10 µm in diameter, respectively, measured in micrograms per cubic metre (µg/m³). |
| `AQI` | Illustrative annual average Air Quality Index. Higher values indicate poorer air quality. |

## Results from the original 18-record sample

- **Filter** · Choose `2`, enter `2024`, then `100`. The rows returned in descending AQI order are Delhi (175), Kolkata (127), Mumbai (104) and Pune (102).
- **Statistics** · Choose `3`. Across the 18 rows, mean AQI is 110.39, minimum AQI is 76 and maximum AQI is 179.
- **Charts** · Choose `5` and enter `Delhi` to see AQI move from 169 to 179 to 175. Choose `6` and enter `2024` to see Delhi (2.91%) and Bengaluru (2.73%) lead the sample in EV share. Choose `7` to see Delhi (174.33) and Chennai (79.67) at the ends of the average AQI ranking.

Delhi's sample fleet grew from 121.8 to 130.7 lakh vehicles while AQI rose and then fell. Estimating how much pollution came from traffic would require additional evidence on vehicle use, weather and other pollution sources.

## Viva questions

| Question | Answer |
| --- | --- |
| How does the program read and inspect the source data? | `pd.read_csv()` loads the CSV into a DataFrame. `head()` and `tail()` show sample rows. `shape` gives dimensions, `dtypes` gives column types and `isna().sum()` counts missing entries. |
| What is a Series? | A one-dimensional labelled collection. Selecting a single column, such as `data["AQI"]`, returns a Series. |
| How do filtering and sorting work? | A Boolean condition selects rows. `&` joins the year and minimum-AQI conditions. `sort_values(..., ascending=False)` places higher AQI values first. |
| What do `mean()`, `min()`, `max()` and `count()` do? | They return the average, smallest value, largest value and number of non-missing values, respectively. |
| Why use `groupby("City")`? | It puts the rows for each city together. Applying `mean()` gives each measurement's average across the sample years for that city. |
| Why use three kinds of chart? | A line chart shows one city's change over time. Vertical bars compare EV share across cities in one year. Horizontal bars show the city AQI ranking and leave room for city names. |
| How are outputs saved? | `to_csv(..., index=False)` writes the summary without an extra row-number column. `savefig()` saves a PNG before `show()` opens the chart. |
| How does the menu repeat? | A `while` loop prints the menu. An `if-elif-else` chain runs the selected option. Option `0` plays the closing animation and uses `break` to exit. |

The project applies the CSV, Pandas and Matplotlib topics from Unit 1. [CBSE Class XII Informatics Practices syllabus, 2026–27](https://cbseacademic.nic.in/web_material/CurriculumMain27/SecPart2/Informatics_Practices_SecP2_2026-27.pdf#page=5)

![Animated thank-you screen](thank_you.gif)
