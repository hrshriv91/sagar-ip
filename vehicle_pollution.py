# Analysis of Vehicle Pollution in India
# CBSE Class 12 Informatics Practices (065)

import pandas as pd
import matplotlib.pyplot as plt


def choose_year(years):
    """Read a year and check that it is present in the CSV."""
    print("Available years:", *years)
    try:
        year = int(input("Enter a year: "))
    except ValueError:
        print("Enter a whole number for the year.")
        return None

    if year not in years:
        print("There are no records for that year.")
        return None
    return year


def finish_chart(title, x_label, y_label, grid_axis, filename):
    """Add labels and an optional PNG export to the current chart."""
    plt.title(title, pad=36)
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), frameon=False)
    plt.grid(axis=grid_axis, linestyle="--", alpha=0.35)
    plt.figtext(0.98, 0.02, "Illustrative data", ha="right", fontsize=9)
    plt.tight_layout(rect=(0, 0.05, 1, 1))

    # Save before showing the chart so the saved PNG includes the full figure.
    if input("Save chart as a PNG? (y/n): ").strip().lower() == "y":
        plt.savefig(filename, dpi=180)
        print("Saved", filename)
    plt.show()
    plt.close()


def draw_thank_you(frame):
    """Draw one frame of the closing animation."""
    plt.clf()
    title_size = 32 + 2 * min(frame, 5)
    plt.figtext(0.5, 0.6, "Thank you!", ha="center", va="center",
                color="white", fontsize=title_size, weight="bold")
    plt.figtext(0.5, 0.43, "Analysis of Vehicle Pollution in India",
                ha="center", va="center", color="#D0DAE8", fontsize=12)

    # Move the highlight from one dot to the next on each frame.
    for dot in range(3):
        color = "#FFD36A" if dot == frame % 3 else "#556985"
        plt.figtext(0.44 + 0.06 * dot, 0.28, "\u25cf", ha="center",
                    va="center", color=color, fontsize=13)


def show_thank_you():
    """Play the closing animation in a Matplotlib window."""
    if plt.get_backend().lower() == "agg":
        return

    window_name = "Thank you!"
    plt.figure(window_name, figsize=(6.4, 3.6), facecolor="#14233D")
    for frame in range(9):
        if not plt.fignum_exists(window_name):
            break
        draw_thank_you(frame)
        plt.pause(0.24)
    plt.close(window_name)


def main(filename="vehicle_pollution_india.csv"):
    # Run the program from the folder containing the input CSV.
    try:
        data = pd.read_csv(filename)
    except FileNotFoundError:
        print("Keep", filename, "in the folder you run the program from.")
        return

    measurements = ["Vehicle_Count_Lakhs", "EV_Share_Percent", "PM2_5", "PM10", "AQI"]
    years = data["Year"].drop_duplicates().sort_values().tolist()

    # Each city has one row per year. Find the mean of each measurement by city.
    city_summary = data.groupby("City")[measurements].mean().add_prefix("Mean_")
    city_summary = city_summary.sort_values("Mean_AQI", ascending=False)
    cities = city_summary.index.sort_values()

    # Assign each city a color so it is easy to recognize across charts.
    palette = [
        "#2455A4", "#147D71", "#B04152", "#7555A6", "#A55722", "#317348",
        "#007DA6", "#A83E80", "#7E6A1F", "#6159C5", "#B95A35", "#3D6978"
    ]
    city_colors = {}
    for position, city in enumerate(cities):
        city_colors[city] = palette[position % len(palette)]

    print("Analysis of Vehicle Pollution in India")
    print("CBSE Class 12 Informatics Practices (065) | Illustrative sample data")

    while True:
        print("""
1. Inspect the dataset
2. Filter by year and minimum AQI
3. Show descriptive statistics
4. Show city-wise averages
5. Line chart of AQI over time for one city
6. Bar chart of EV share by city for one year
7. Horizontal bar chart of average AQI by city
8. Export city-wise averages to CSV
0. Thank you!""")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            print("\nFirst five rows")
            print(data.head().to_string(index=False))
            print("\nLast five rows")
            print(data.tail().to_string(index=False))
            print("\nRows and columns:", data.shape)
            print("\nData types")
            print(data.dtypes.to_string())
            print("\nMissing values by column")
            print(data.isna().sum().to_string())

        elif choice == "2":
            year = choose_year(years)
            if year is None:
                continue

            try:
                minimum_aqi = int(input("Enter the minimum AQI (a whole number): "))
            except ValueError:
                print("Enter a whole number for the minimum AQI.")
                continue
            if minimum_aqi < 0:
                print("The minimum AQI must be zero or greater.")
                continue

            # Both conditions must be true for a row to appear in the result.
            matching_rows = data[(data["Year"] == year) & (data["AQI"] >= minimum_aqi)]
            matching_rows = matching_rows.sort_values("AQI", ascending=False)
            if matching_rows.empty:
                print("No rows meet this AQI threshold for the selected year.")
            else:
                print(matching_rows.to_string(index=False))

        elif choice == "3":
            values = data[measurements]
            # Each calculation gives a Series with one result per measurement.
            statistics = pd.DataFrame({
                "Mean": values.mean().round(2),
                "Maximum": values.max(),
                "Minimum": values.min(),
                "Count": values.count()
            })
            print("\nStatistics across all sample city-year records")
            print(statistics.to_string())

        elif choice == "4":
            print("\nCity-wise means across the years in the sample")
            print(city_summary.round(2).to_string())

        elif choice == "5":
            print("Available cities:", ", ".join(cities))
            city = input("Enter a city: ").strip().title()
            city_rows = data[data["City"] == city].sort_values("Year")
            if city_rows.empty:
                print("This city was not found in the dataset.")
                continue

            plt.figure(figsize=(8, 4.8))
            plt.plot(city_rows["Year"], city_rows["AQI"], color=city_colors[city],
                     marker="o", markerfacecolor="#FFD36A", markersize=8,
                     linewidth=2, label="Annual average AQI", zorder=3)
            plt.xticks(city_rows["Year"])
            finish_chart(f"AQI over time in {city}", "Year", "AQI (index)", "y",
                         "aqi_trend.png")

        elif choice == "6":
            year = choose_year(years)
            if year is None:
                continue
            year_rows = data[data["Year"] == year]
            year_rows = year_rows.sort_values("EV_Share_Percent", ascending=False)

            # Give city labels more room when the selected year has many cities.
            many_cities = len(year_rows) > 8
            plt.figure(figsize=(11, 5.6) if many_cities else (8, 4.8))
            plt.bar(year_rows["City"], year_rows["EV_Share_Percent"],
                    color=year_rows["City"].map(city_colors),
                    label="EV share", zorder=3)
            if many_cities:
                plt.xticks(rotation=55, ha="right")
            finish_chart(f"EV share by city in {year}", "City",
                         "Share of registered vehicles (%)", "y", f"ev_share_{year}.png")

        elif choice == "7":
            # barh draws the first entry at the bottom, so sort from low to high.
            ranking = city_summary.sort_values("Mean_AQI")
            plt.figure(figsize=(8, 4.8))
            plt.barh(ranking.index, ranking["Mean_AQI"],
                     color=ranking.index.map(city_colors),
                     label="Mean AQI across sample years", zorder=3)
            finish_chart("Average AQI by city", "Mean AQI (index)", "City", "x",
                         "average_aqi_by_city.png")

        elif choice == "8":
            # Move the City index into a regular column before exporting.
            city_summary.round(2).reset_index().to_csv("city_summary.csv", index=False)
            print("Saved city_summary.csv")

        elif choice == "0":
            print("Thank you for using the project!")
            show_thank_you()
            break

        else:
            print("Enter a menu option from 0 to 8.")


if __name__ == "__main__":
    main()
