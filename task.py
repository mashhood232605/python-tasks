
import pandas as pd


class WeatherReport:

    def __init__(self, file_name):
        self.df = pd.read_csv(file_name)
        self.df["Date"] = pd.to_datetime(self.df["Date"])

    # Original Data
    def show_data(self):
        print("The Original Data is:\n", self.df)

    # 1. Yearly Report
    def yearly_report(self, year):

        year_data = self.df[self.df["Date"].dt.year == year]

        highest = year_data.loc[year_data["Temperature"].idxmax()]
        lowest = year_data.loc[year_data["Temperature"].idxmin()]
        humid = year_data.loc[year_data["Humidity"].idxmax()]

        print("\nYEARLY REPORT")

        print("Highest:", highest["Temperature"], "C on",
              highest["Date"].strftime("%B %d"))

        print("Lowest:", lowest["Temperature"], "C on",
              lowest["Date"].strftime("%B %d"))

        print("Humid:", humid["Humidity"], "% on",
              humid["Date"].strftime("%B %d"))

    # 2. Monthly Average
    def monthly_average(self, month):

        month_data = self.df[self.df["Date"].dt.month == month]

        print("\nMONTHLY AVERAGE")

        print("Average Temperature:",
              round(month_data["Temperature"].mean(), 2), "C")

        print("Average Humidity:",
              round(month_data["Humidity"].mean(), 2), "%")

    # 3. Temperature Chart
    def temperature_chart(self, year):

        year_data = self.df[self.df["Date"].dt.year == year]

        print("\nTEMPERATURE CHART")

        for index, row in year_data.iterrows():

            print(row["Date"].strftime("%d"),
                  "+" * int(row["Temperature"]),
                  row["Temperature"], "C")

    # 4. Bonus Chart
    def bonus_chart(self, month):

        month_data = self.df[self.df["Date"].dt.month == month]

        month_data = month_data.sort_values(
            by="Temperature",
            ascending=False
        )

        print("\nBONUS CHART")

        for index, row in month_data.iterrows():

            print(row["Date"].strftime("%d"),
                  "+" * int(row["Temperature"]),
                  row["Temperature"], "C")




weather = WeatherReport("new.txt")



weather.show_data()
weather.yearly_report(2025)
weather.monthly_average(1)
weather.temperature_chart(2025)
weather.bonus_chart(1)
