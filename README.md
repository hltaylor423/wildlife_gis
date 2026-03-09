# Wildlife GIS Analysis

**A Python module for fetching, cleaning, storing, and analyzing wildlife observation data with GIS.**

This project demonstrates a full data pipeline for conservation and ecological analysis, including:

- Pulling real-time wildlife data from APIs (GBIF, eBird, Movebank)  
- Cleaning and standardizing messy observation data  
- Storing cleaned data in a PostGIS database  
- Performing GIS analysis: species density maps, biodiversity hotspots, and migration corridors  
- Generating portfolio-ready map outputs  

---

## 📂 Project Structure

```plaintext
wildlife_gis/             # Python module
├── fetch/                # Pull data from APIs
├── clean/                # Clean and preprocess data
├── db/                   # Database connection and insertion
├── gis/                  # GIS analysis functions
├── utils.py              # Helper functions
main.py                   # Entry point for full workflow
config.py                 # API keys, database info, and parameters
requirements.txt
setup.py
README.md

---

### Reference Data

GBIF API
 — Global Biodiversity Information Facility, species occurrence data

eBird API
 — Bird observation data

Movebank
 — GPS tracking and migration data for animals