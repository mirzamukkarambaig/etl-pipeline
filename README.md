# Air Quality ETL Pipeline

A small ETL (extract, transform, load) job. It **extracts** the current air
quality for Lahore from the OpenWeatherMap Air Pollution API, **transforms** the
response into rows, and **loads** them into a MySQL database.

## What gets stored

[queries.sql](queries.sql) creates the `AirQualityDB` database with four tables:

| Table | Holds |
|---|---|
| `locations` | Each city's code, name and coordinates |
| `components` | The 8 pollutants measured (CO, NO, NO₂, O₃, SO₂, PM2.5, PM10, NH₃) and their units |
| `air_quality` | One row per reading: the overall AQI value and when it was measured |
| `concentrations` | The level of each pollutant in that reading |

## Files

- [main.py](main.py): calls the API and inserts the rows
- [utils.py](utils.py): an HTTP helper with error handling
- [config.py](config.py): database settings and the API endpoint

## Run

1. Create the database: `mysql -u root < queries.sql`
2. Get a free API key from [openweathermap.org](https://openweathermap.org/api/air-pollution).
3. Run the pipeline:

```bash
pip install mysql-connector-python requests
export OPENWEATHER_API_KEY="your-key"
python3 main.py
```

Change the database user and password in `config.py` if yours aren't the defaults.
