def recommend_crop(season):
<<<<<<< HEAD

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
=======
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
>>>>>>> a4ef66c4491c70ab28a8fb162bad437f4727cd48
            "Vegetables"
        ]
    }

<<<<<<< HEAD
    return crops.get(
        season,
        ["No recommendation available"]
=======
    # Fallback to a clear error array if a season doesn't match
    return crops.get(
        season,
        ["No crop recommendation found for this season"]
<<<<<<< HEAD
=======
    )def recommend_crop(season):
<<<<<<< HEAD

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
=======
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
>>>>>>> a4ef66c4491c70ab28a8fb162bad437f4727cd48
            "Vegetables"
        ]
    }

<<<<<<< HEAD
    return crops.get(
        season,
        ["No recommendation available"]
=======
    # Fallback to a clear error array if a season doesn't match
    return crops.get(
        season,
        ["No crop recommendation found for this season"]
>>>>>>> 22968a2095771af8758c3778c11afc85a1db180e
>>>>>>> a4ef66c4491c70ab28a8fb162bad437f4727cd48
    )