def recommend_crop(season):
    """
    Recommends crops based on the agricultural season in Telangana.
    Returns:
        tuple: (list_of_crops, status_description)
    """

    if not season:
        return (
            ["No recommendation available"],
            "⚠️ No season specified by the user."
        )

    season = season.strip().lower()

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

<<<<<<< HEAD
    if season in crops:
        crop_list = crops[season]
        return (
            crop_list,
            f"✅ Recommended crops for Telangana {season.capitalize()} season."
        )

    return (
        ["No crop recommendation found"],
        f"⚠️ Invalid season '{season}'. Please enter Kharif, Rabi, or Summer."
=======
    # Fallback to a clear error array if a season doesn't match
    return crops.get(
        season,
        ["No crop recommendation found for this season"]
>>>>>>> ff234495eff6305380efb211de895f8e8ea85b59
    )