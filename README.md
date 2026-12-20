# Urban Heat Island Effect – Data Visualization Prototype

A static, interactive web dashboard for exploring the Urban Heat Island (UHI) Effect. It compares urban and rural temperatures, visualizes temperature trends, examines vegetation index relationships, and calculates UHI intensity.

## Run locally
Open `index.html` in a modern web browser. An internet connection is required for the charting and CSV parsing libraries loaded from CDN.

## Publish with GitHub Pages
1. Upload `index.html`, `style.css`, `script.js`, and this README to the root of your GitHub repository.
2. Open the repository **Settings → Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**.
4. Select **main** and **/(root)**, then save.
5. Wait for GitHub Pages to publish. Your app URL will be shown in the Pages section.

## CSV format
The uploaded CSV must contain these exact column names:
`Date,Location,Area_Type,Temperature_C,Vegetation_Index`

`Area_Type` values should be `Urban` or `Rural`.

## Note
The included sample data is illustrative data from the project report (Hyderabad observations dated May 1–4, 2024). It is not real-time weather data. UHI intensity is calculated as average urban temperature minus average rural temperature.
