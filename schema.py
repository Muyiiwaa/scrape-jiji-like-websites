from pydantic import BaseModel
from typing import List, Optional, Any



class AttrItem(BaseModel):
    name: str
    value: Any
    unit: Optional[str] = None
    semantic_value: Optional[str] = None


class BadgeInfo(BaseModel):
    label: Optional[str] = None
    slug: Optional[str] = None
    service_type: Optional[str] = None


class PriceObj(BaseModel):
    value: Optional[float]
    view: Optional[str]
    period: Optional[str]


class PaidInfo(BaseModel):
    text: str
    package: Optional[str]= None
    package_title: Optional[str] = None

class Listing(BaseModel):
    id: int
    title: str
    category_name: str
    count_images: int
    details: Optional[str] = None
    short_description: Optional[str]
    region: Optional[str]
    region_slug: Optional[str]
    price_obj: Optional[PriceObj] = None
    badge_info: Optional[BadgeInfo] = None
    attrs: Optional[List[AttrItem]] = None


