# ADSSU Campus Parking Monitoring
Prototype using 5,000 synthetic parking transactions and 150 hypothetical slots. No actual university records or affiliation are implied. Historical dates are September–December 2026. All historical transactions have completed exits; the live dashboard may initially show zero occupancy. Add entries to test it. Changes are session-only; export records before closing. No camera, authentication, sensor integration or persistent database is included.

## Run locally
`pip install -r requirements.txt`

`streamlit run app.py`

## Deploy
Extract ZIP, upload its contents to a GitHub repository root, then visit https://share.streamlit.io/ and create an app using that repository, branch main, and app.py as entry point.

## Dataset
`data/parking.csv` contains synthetic transactions; `data/slots.csv` contains the slot inventory. Run `python generate.py` to recreate both. Vehicle IDs are fictional; repeated IDs are not guaranteed to represent consistent vehicle profiles. Replace with validated anonymized campus data before research conclusions.
