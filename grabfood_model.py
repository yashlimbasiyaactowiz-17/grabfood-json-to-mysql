from pydantic import BaseModel
from typing import List, Optional, Dict


class MenuItem(BaseModel):
    item_id: Optional[str]
    name: Optional[str]
    available: Optional[bool]
    price_rm: Optional[float]
    imgHref: Optional[str]
    description: Optional[str]
    category_name: Optional[str]


class Restaurant(BaseModel):
    id: Optional[str]
    name: Optional[str]
    cuisine: Optional[str]
    restaurant_logo: Optional[str]
    timeZone: Optional[str]
    estimated_delivery_time: Optional[int]
    distanceInKm: Optional[float]
    tips: Optional[str]
    rating: Optional[float]
    voteCount: Optional[int]
    deliverBy: Optional[str]
    radius: Optional[int]
    timing: Optional[Dict]
    menu: List[MenuItem]