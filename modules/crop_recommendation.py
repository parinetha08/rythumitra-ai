def recommend_crop(district, season, soil_type, water_availability):

   crops = [

    # 🌾 Kharif crops
    {
        "crop": "Cotton",
        "season": "Kharif",
        "soil": "Black",
        "water": "Medium",
        "districts": ["Warangal", "Adilabad", "Khammam"],
        "reason": "High market demand and suitable for black soil regions",
        "profit": "High",
        "risk": "Medium"
    },
    {
        "crop": "Paddy (Rice)",
        "season": "Kharif",
        "soil": "Black",
        "water": "High",
        "districts": ["Karimnagar", "Warangal", "Nalgonda"],
        "reason": "Staple food crop requiring high rainfall and water",
        "profit": "High",
        "risk": "Medium"
    },
    {
        "crop": "Maize",
        "season": "Kharif",
        "soil": "Red",
        "water": "Medium",
        "districts": ["Nizamabad", "Medak", "Adilabad"],
        "reason": "Stable yield and moderate water requirement",
        "profit": "Medium",
        "risk": "Low"
    },
    {
        "crop": "Millets",
        "season": "Kharif",
        "soil": "Sandy",
        "water": "Low",
        "districts": ["All"],
        "reason": "Climate-resilient and drought tolerant crop",
        "profit": "Medium",
        "risk": "Low"
    },
    {
        "crop": "Soybean",
        "season": "Kharif",
        "soil": "Black",
        "water": "Medium",
        "districts": ["Nizamabad", "Medak"],
        "reason": "High oil seed demand in market",
        "profit": "High",
        "risk": "Medium"
    },

    # 🌾 Rabi crops
    {
        "crop": "Wheat",
        "season": "Rabi",
        "soil": "All",
        "water": "Medium",
        "districts": ["All"],
        "reason": "Staple food crop grown in winter season",
        "profit": "Medium",
        "risk": "Low"
    },
    {
        "crop": "Chickpea (Gram)",
        "season": "Rabi",
        "soil": "Red",
        "water": "Low",
        "districts": ["Medak", "Nizamabad", "Warangal"],
        "reason": "Low water requirement pulse crop",
        "profit": "Medium",
        "risk": "Low"
    },
    {
        "crop": "Sunflower",
        "season": "Rabi",
        "soil": "Red",
        "water": "Medium",
        "districts": ["Nalgonda", "Medak"],
        "reason": "Oil seed crop with steady market demand",
        "profit": "Medium",
        "risk": "Medium"
    },
    {
        "crop": "Barley",
        "season": "Rabi",
        "soil": "Sandy",
        "water": "Low",
        "districts": ["Medak", "Nizamabad"],
        "reason": "Low water requirement and hardy crop",
        "profit": "Low",
        "risk": "Low"
    },

    # 🌞 Summer crops
    {
        "crop": "Groundnut",
        "season": "Summer",
        "soil": "Sandy",
        "water": "Low",
        "districts": ["Mahabubnagar", "Anantapur"],
        "reason": "Drought resistant and oil seed crop",
        "profit": "Medium",
        "risk": "Low"
    },
    {
        "crop": "Watermelon",
        "season": "Summer",
        "soil": "Sandy",
        "water": "Medium",
        "districts": ["All"],
        "reason": "High demand summer fruit crop",
        "profit": "High",
        "risk": "Medium"
    },

    # 🌿 Cash & high value crops
    {
        "crop": "Sugarcane",
        "season": "Kharif",
        "soil": "Black",
        "water": "High",
        "districts": ["Khammam", "Nalgonda"],
        "reason": "Long duration high revenue crop",
        "profit": "High",
        "risk": "Medium"
    },
    {
        "crop": "Chilli",
        "season": "Rabi",
        "soil": "Red",
        "water": "Medium",
        "districts": ["Guntur", "Warangal"],
        "reason": "High export demand but pest sensitive",
        "profit": "High",
        "risk": "High"
    },
    {
        "crop": "Onion",
        "season": "Rabi",
        "soil": "Red",
        "water": "Medium",
        "districts": ["All"],
        "reason": "Highly demanded vegetable crop",
        "profit": "High",
        "risk": "Medium"
    }
]

    results = []

    for c in crops:

        score = 0

        # Matching logic
        if c["season"] == season:
            score += 30

        if c["soil"] == soil_type or c["soil"] == "All":
            score += 25

        if c["water"] == water_availability:
            score += 25

        if district in c["districts"] or "All" in c["districts"]:
            score += 20

        results.append({
            "crop": c["crop"],
            "score": score,
            "reason": c["reason"],
            "profit": c["profit"],
            "risk": c["risk"]
        })

    # sort top crops
    results = sorted(results, key=lambda x: x["score"], reverse=True)

    return results[:3]