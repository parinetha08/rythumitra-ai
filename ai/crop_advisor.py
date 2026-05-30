def recommend_crop(season):

    season = season.lower()

    crops = {
        "kharif": [
            "Paddy",
            "Cotton",
            "Maize"
        ],

        "rabi": [
            "Wheat",
            "Chickpea",
            "Sunflower"
        ],

        "summer": [
            "Groundnut",
            "Vegetables"
        ]
    }

    return crops.get(
        season,
        ["No recommendation available"]
    )