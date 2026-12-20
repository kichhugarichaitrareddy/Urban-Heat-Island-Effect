# Urban Heat Island Effect – Data Visualization Using Python

An interactive Streamlit prototype for exploring urban and rural temperature differences, vegetation index patterns, and Urban Heat Island Intensity (UHII).

## Features

- Dashboard metrics for average urban temperature, average rural temperature, UHII, and valid observations.
- Upload a CSV dataset and analyze it in the dashboard.
- Five visualizations: bar chart, line graph, scatter plot, box plot, and heatmap.
- View and download the processed dataset.
- Built-in illustrative sample data so the dashboard opens immediately.

## Dataset format

The CSV must contain these columns:

| Column | Description |
|---|---|
| `Date` | Date of temperature observation |
| `Location` | Observation location |
| `Area_Type` | `Urban` or `Rural` |
| `Temperature_C` | Temperature in Celsius |
| `Vegetation_Index` | Numerical vegetation index |

A sample file named `urban_heat_data.csv` is included.

## Run locally

1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the dashboard:

   ```bash
   streamlit run app.py
   ```

5. Open the local URL shown in the terminal (usually `http://localhost:8501`).

## Deploy using GitHub and Streamlit Community Cloud

1. Create a GitHub repository and upload all four project files: `app.py`, `requirements.txt`, `urban_heat_data.csv`, and `README.md`.
2. Sign in to [Streamlit Community Cloud](https://share.streamlit.io/) using GitHub.
3. Select **Create app**, choose your repository and branch, and set the main file path to `app.py`.
4. Deploy. Streamlit will install packages from `requirements.txt` and publish the app.

## UHII formula

`UHII = Average Urban Temperature - Average Rural Temperature`

## Important note

The included sample observations are illustrative values based on the project's report, not live measurements or verified current Hyderabad weather data. Replace them with reliable observations before making real-world environmental claims.
