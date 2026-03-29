import pandas as pd
import matplotlib.pyplot as plt

def analyze_covid_data(country=None):
    # Load dataset (online)
    url = "https://raw.githubusercontent.com/datasets/covid-19/master/data/countries-aggregated.csv"
    df = pd.read_csv(url)

    # Preprocessing
    df['Date'] = pd.to_datetime(df['Date'])
    df.fillna(0, inplace=True)

    # Filter by country or global
    if country:
        df = df[df['Country'] == country]
        title = f"COVID-19 Efeects IN {country}"
    else:
        df = df.groupby('Date').sum().reset_index()
        title = "COVID-19 Global Trend"

    # Moving Average (7 days)
    df['Conf_MA'] = df['Confirmed'].rolling(7).mean()
    df['Death_MA'] = df['Deaths'].rolling(7).mean()

    # Plot
    plt.figure(figsize=(12,6))

    plt.plot(df['Date'], df['Confirmed'], label='Confirmed', alpha=0.3)
    plt.plot(df['Date'], df['Conf_MA'], label='Confirmed (7-day avg)', linewidth=2)

    plt.plot(df['Date'], df['Deaths'], label='Deaths', alpha=0.3)
    plt.plot(df['Date'], df['Death_MA'], label='Deaths (7-day avg)', linewidth=2)

    plt.title(title)
    plt.xlabel("Date")
    plt.ylabel("Cases")
    plt.legend()
    plt.grid(True)
    plt.xticks(rotation=45)
    plt.tight_layout()

    # Save + Show
    plt.savefig("covid_trend.png")
    plt.show()

    # Summary
    print("\n📊 Summary")
    print("Total Confirmed:", int(df['Confirmed'].iloc[-1]))
    print("Total Deaths:", int(df['Deaths'].iloc[-1]))
    print("Fatality Rate: {:.2f}%".format(
        df['Deaths'].iloc[-1] / df['Confirmed'].iloc[-1] * 100
    ))

# Run
analyze_covid_data(country='India')   # change country or keep None