from pydantic import ValidationError
from schema import Listing
import pandas as pd
import json
from typing import List
import logging
from logging import getLogger


# configure logger
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = getLogger(__name__)


# setup function for loading the file.
def get_json_data() -> List:
    """loads the json data"""

    with open(file="house_rent.json", mode = "r") as file:
        data = json.load(file)

    return data['adverts_list']['adverts']


# function for checking number of entries on the page.
def check_number_of_listings(data: dict) -> int:
    """returns the number of listings in a single listing page."""
    return len(data)


# function for converting listing json to a pydantic BaseModel.
def get_clean_listing(data: List[dict]) -> List[Listing]:
    """return cleaned Listing pydantic object."""
    no_of_listings = check_number_of_listings(data)
    listing_list = []
    for item in data:
        try:
            listing = Listing(**item)
            listing_list.append(listing)
        except ValidationError as err:
            logger.error(f"Encounterd Error. Detail: {err}")
            continue
    logger.info(f"processed a total of {no_of_listings}, skipped: {no_of_listings - len(listing_list)}")
    
    return listing_list

    
# create the dataframe.
def make_df(listings: List[Listing]) -> pd.DataFrame:
    data_list = []
    for listing in listings:
        flat_data = {
        "id": listing.id,
        "title": listing.title,
        "short_description": listing.short_description,
        "region": listing.region,
        "price_value": listing.price_obj.value if listing.price_obj else None,
        "price_view": listing.price_obj.view if listing.price_obj else None,
        "badge_label": listing.badge_info.label if listing.badge_info else None,
        "period": listing.price_obj.value if listing.price_obj else None,
        "badge_slug": listing.badge_info.slug if listing.badge_info else None}

        for attr in listing.attrs:
            flat_data[attr.name] = attr.value

        data_list.append(flat_data)
    
    final_data = pd.DataFrame(data_list)

    return final_data





if __name__ == "__main__":
    clean_listings = get_clean_listing(data=get_json_data())
    data = make_df(listings=clean_listings)
    print(data.head())
    print(data.shape)
    
