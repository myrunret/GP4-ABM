
import requests
import pandas as pd

URLS = {
    "People_with driver's_licenses": "https://opendata.cbs.nl/ODataApi/odata/83488NED",
    "Mobility_per_person": "https://opendata.cbs.nl/ODataApi/odata/84713NED",
    "Active_cars": "https://opendata.cbs.nl/ODataApi/odata/85237NED"
}

def get_json(url, endpoint, params=None):
    response = requests.get(
        f"{url}/{endpoint}",
        params=params,
        timeout=60
    )
    response.raise_for_status()
    return response.json()

datasets = {}

for name, url in URLS.items():
    endpoints = pd.DataFrame(get_json(url, "")["value"])
    sample = pd.DataFrame(
        get_json(url, "TypedDataSet", {"$top": 100})["value"]
    )

    sample.to_csv(f"{name}.csv", index=False)