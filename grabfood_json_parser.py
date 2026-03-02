import gzip
import json
import os
from grabfood_model import Restaurant, MenuItem


def load_json_files(path): # load functioon to load the json zip pages files
    data_list = []
    for file in os.listdir(path):
        fullpath = os.path.join(path, file)
        try:
            with gzip.open(fullpath, 'rt', encoding='utf-8') as f:
                data = json.load(f)
                if isinstance(data, dict):
                    data_list.append(data)
        except:
            pass
    return data_list


def parse_data(raw_data): # parse the json data
    restaurants = []

    for extract in raw_data:
        merchant = extract.get("merchant") or {} # if merchant is not found, use empty dictionary
        menu = merchant.get("menu", {})
        categories = menu.get("categories", [])

        menu_items = [] # a list to store menu items

        for category in categories: # iterate over categories
            category_name = category.get("name")
            items = category.get("items", [])

            for item in items:
                raw_price = item.get("priceV2", {}).get("amountDisplay", 0)
                try:
                    price = float(str(raw_price).replace("RM", "").strip()) #remove RM and whitespace
                except:
                    price = 0.0

                menu_items.append( # add menu items to the list
                    # menu item object for class of models
                    MenuItem(
                        item_id=item.get("ID"),
                        name=item.get("name"),
                        available=True if item.get("available") else False,
                        price_rm=price,
                        imgHref=item.get("imgHref"),
                        description=item.get("description"),
                        category_name=category_name
                    )
                )

        restaurants.append( # restaurants list
            # restaurant object for class of models
            Restaurant(
                id=merchant.get("ID"),
                name=merchant.get("name"),
                cuisine=merchant.get("cuisine"),
                restaurant_logo=merchant.get("photoHref"),
                timeZone=merchant.get("timeZone"),
                estimated_delivery_time=merchant.get("ETA"),
                distanceInKm=merchant.get("distanceInKm"),
                tips=str(merchant.get("sofConfiguration", {}).get("tips")),
                rating=merchant.get("rating"),
                voteCount=merchant.get("voteCount"),
                deliverBy=merchant.get("deliverBy"),
                radius=merchant.get("radius"),
                timing=merchant.get("openingHours", {}),
                menu=menu_items # menu items
            )
        )

    return restaurants