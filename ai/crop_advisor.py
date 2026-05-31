def recommend_crop(season):
    """
    Recommends crops based on the agricultural season in Telangana.
    """
    # Clean up the input string by converting to lowercase and stripping extra spaces
    if not season:
        return ["No recommendation available"]
        
    season = str(season).strip().lower()

    crops = {
        "kharif": [
            "Paddy (Rice)",
            "Cotton",
            "Maize (Corn)",
            "Red Gram"
        ],
        "rabi": [
            "Bengal Gram (Chickpea)",
            "Groundnut",
            "Maize",
            "Sunflower"
        ],
        "summer": [
            "Green Gram",
            "Sesamum",
            "Watermelon",
            "Vegetables"
        ]
    }

    # Fallback to a clear error array if a season doesn't match
    return crops.get(
        season,
        ["No crop recommendation found for this season"]
    )