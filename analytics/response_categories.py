from datetime import timedelta

from models.response_category import ResponseCategory


RESPONSE_CATEGORIES = [

    {
        "category": ResponseCategory.INSTANT,
        "minimum": timedelta(seconds=0),
        "maximum": timedelta(seconds=10),
        "label": "Less than 10 seconds"
    },

    {
        "category": ResponseCategory.QUICK,
        "minimum": timedelta(seconds=10),
        "maximum": timedelta(minutes=1),
        "label": "10 seconds – 1 minute"
    },
    {
        "category": ResponseCategory.NORMAL,
        "minimum": timedelta(minutes=1),
        "maximum": timedelta(minutes=5),
        "label": "1 minute – 5 minutes"
    },
    {
        "category": ResponseCategory.DELAYED,
        "minimum": timedelta(minutes=5),
        "maximum": timedelta(minutes=30),
        "label": "5 minutes – 30 minutes"
    },
    {
        "category": ResponseCategory.LONG_BREAK,
        "minimum": timedelta(minutes=30),
        "maximum": timedelta(hours=6),
        "label": "30 minutes – 6 hours"
    },
    {
        "category": ResponseCategory.OFFLINE,
        "minimum": timedelta(hours=6),
        "maximum": timedelta(days=1),
        "label": "6 hours – 1 day"
    },
    {
        "category": ResponseCategory.RESUMED,
        "minimum": timedelta(days=1),
        "maximum": None,
        "label": "More than 1 day"
    },

]