TELANGANA_DISTRICTS = [
    "Adilabad",
    "Bhadradri Kothagudem",
    "Hanamkonda",
    "Hyderabad",
    "Jagtial",
    "Jangaon",
    "Jayashankar Bhupalpally",
    "Jogulamba Gadwal",
    "Kamareddy",
    "Karimnagar",
    "Khammam",
    "Komaram Bheem Asifabad",
    "Mahabubabad",
    "Mahabubnagar",
    "Mancherial",
    "Medak",
    "Medchal-Malkajgiri",
    "Mulugu",
    "Nagarkurnool",
    "Nalgonda",
    "Narayanpet",
    "Nirmal",
    "Nizamabad",
    "Peddapalli",
    "Rajanna Sircilla",
    "Rangareddy",
    "Sangareddy",
    "Siddipet",
    "Suryapet",
    "Vikarabad",
    "Wanaparthy",
    "Warangal",
    "Yadadri Bhuvanagiri",
]

SEASONS = ["Kharif", "Rabi", "Summer"]

SOIL_TYPES = [
    "Black Soil",
    "Red Soil",
    "Alluvial Soil",
    "Laterite Soil",
    "Sandy Soil",
    "Clay Soil",
    "Loamy Soil",
]

WATER_OPTIONS = [
    "Low",
    "Medium",
    "High",
    "Rainfed",
    "Canal Irrigation",
    "Borewell Irrigation",
]

FARM_SIZES = ["Below 2 Acres", "2-5 Acres", "5-10 Acres", "10+ Acres"]

DISTRICT_SUITABILITY = {
    "Warangal": ["Cotton", "Maize", "Chilli", "Turmeric", "Red Gram"],
    "Hanamkonda": ["Cotton", "Maize", "Chilli", "Paddy", "Red Gram"],
    "Nizamabad": ["Paddy", "Turmeric", "Maize", "Soybean", "Bengal Gram"],
    "Khammam": ["Cotton", "Chilli", "Groundnut", "Paddy", "Sugarcane"],
    "Karimnagar": ["Paddy", "Maize", "Cotton", "Bengal Gram", "Sesame"],
    "Adilabad": ["Cotton", "Soybean", "Red Gram", "Maize", "Jowar"],
    "Mahabubnagar": ["Groundnut", "Red Gram", "Castor", "Jowar", "Bengal Gram"],
    "Nalgonda": ["Paddy", "Cotton", "Red Gram", "Sweet Lime", "Chilli"],
    "Medak": ["Maize", "Cotton", "Bengal Gram", "Jowar", "Vegetables"],
    "Rangareddy": ["Vegetables", "Maize", "Flowers", "Tomato", "Groundnut"],
    "Sangareddy": ["Sugarcane", "Cotton", "Maize", "Bengal Gram", "Paddy"],
    "Siddipet": ["Paddy", "Maize", "Cotton", "Red Gram", "Sesame"],
    "Jagtial": ["Paddy", "Turmeric", "Maize", "Cotton", "Bengal Gram"],
    "Kamareddy": ["Paddy", "Maize", "Soybean", "Bengal Gram", "Turmeric"],
    "Suryapet": ["Paddy", "Cotton", "Chilli", "Red Gram", "Groundnut"],
    "Vikarabad": ["Red Gram", "Jowar", "Maize", "Groundnut", "Bengal Gram"],
    "Wanaparthy": ["Groundnut", "Red Gram", "Jowar", "Castor", "Sesame"],
    "Narayanpet": ["Red Gram", "Jowar", "Groundnut", "Castor", "Cotton"],
    "Nirmal": ["Cotton", "Soybean", "Maize", "Red Gram", "Turmeric"],
    "Peddapalli": ["Paddy", "Cotton", "Maize", "Bengal Gram", "Sesame"],
    "Rajanna Sircilla": ["Paddy", "Cotton", "Maize", "Bengal Gram", "Vegetables"],
    "Yadadri Bhuvanagiri": ["Paddy", "Cotton", "Red Gram", "Vegetables", "Groundnut"],
}

WATER_EQUIVALENTS = {
    "Low": {"Low", "Rainfed"},
    "Medium": {"Medium", "Borewell Irrigation", "Rainfed"},
    "High": {"High", "Canal Irrigation", "Borewell Irrigation"},
}

WATER_PRIORITY = {
    "Low": ["Low"],
    "Rainfed": ["Low"],
    "Medium": ["Medium", "Low"],
    "Borewell Irrigation": ["Medium", "High"],
    "High": ["High", "Medium"],
    "Canal Irrigation": ["High"],
}

CROP_REASON_DETAILS = {
    "Cotton": "Good cash crop for black/red soils, but monitor sucking pests and bollworm.",
    "Paddy": "Best when reliable water is available; stable demand and lower market risk.",
    "Maize": "Shorter duration crop with balanced cost, moderate water need, and steady feed demand.",
    "Red Gram": "Excellent low-water pulse crop for rainfed fields and intercropping systems.",
    "Bengal Gram": "Strong Rabi pulse option with low irrigation need and good market demand.",
    "Groundnut": "Works well in sandy/red soils and gives oilseed income in lighter soils.",
    "Chilli": "High-profit crop for suitable districts, but needs better pest and price-risk management.",
    "Turmeric": "High-value crop where soil moisture and market linkage are available.",
    "Soybean": "Useful Kharif oilseed/legume option for black soils and moderate water.",
    "Jowar": "Hardy millet crop for drier lands with low input and low water requirement.",
    "Bajra": "Drought-tolerant millet suitable for sandy soils and summer stress conditions.",
    "Green Gram": "Short-duration pulse that fits low-water fields and quick rotations.",
    "Black Gram": "Low-water pulse with good demand and manageable input cost.",
    "Sesame": "Low-water oilseed for light soils, useful where rainfall is uncertain.",
    "Sunflower": "Oilseed option for Rabi/Summer with moderate water and medium market risk.",
    "Castor": "Hardy dryland crop suitable for low rainfall and lighter soils.",
    "Sugarcane": "High-return long-duration crop only when irrigation is dependable.",
    "Tomato": "High-income vegetable crop, but price fluctuation and disease risk are higher.",
    "Onion": "Profitable vegetable option with strong demand and medium storage/price risk.",
    "Vegetables": "Good for small farms near markets where frequent harvesting is possible.",
    "Flowers": "High-value option near urban markets, but needs careful marketing.",
    "Sweet Lime": "Long-term horticulture crop with strong income after establishment.",
}

CROP_MASTER = [
    {"crop": "Cotton", "seasons": ["Kharif"], "soils": ["Black Soil", "Red Soil"], "water": "Medium", "profitability": "High", "risk": "Medium", "market_demand": "High", "profit": "Rs 45,000 - Rs 70,000 per acre", "cost": "Rs 25,000 - Rs 38,000 per acre"},
    {"crop": "Paddy", "seasons": ["Kharif", "Rabi"], "soils": ["Clay Soil", "Alluvial Soil", "Black Soil"], "water": "High", "profitability": "Medium", "risk": "Low", "market_demand": "High", "profit": "Rs 30,000 - Rs 55,000 per acre", "cost": "Rs 28,000 - Rs 42,000 per acre"},
    {"crop": "Maize", "seasons": ["Kharif", "Rabi"], "soils": ["Red Soil", "Loamy Soil", "Black Soil"], "water": "Medium", "profitability": "High", "risk": "Low", "market_demand": "Medium", "profit": "Rs 35,000 - Rs 60,000 per acre", "cost": "Rs 20,000 - Rs 32,000 per acre"},
    {"crop": "Red Gram", "seasons": ["Kharif"], "soils": ["Black Soil", "Red Soil", "Sandy Soil"], "water": "Low", "profitability": "Medium", "risk": "Very Low", "market_demand": "High", "profit": "Rs 25,000 - Rs 45,000 per acre", "cost": "Rs 12,000 - Rs 22,000 per acre"},
    {"crop": "Bengal Gram", "seasons": ["Rabi"], "soils": ["Black Soil", "Loamy Soil"], "water": "Low", "profitability": "High", "risk": "Low", "market_demand": "High", "profit": "Rs 30,000 - Rs 52,000 per acre", "cost": "Rs 14,000 - Rs 24,000 per acre"},
    {"crop": "Groundnut", "seasons": ["Kharif", "Summer"], "soils": ["Sandy Soil", "Red Soil", "Loamy Soil"], "water": "Medium", "profitability": "High", "risk": "Medium", "market_demand": "Medium", "profit": "Rs 32,000 - Rs 58,000 per acre", "cost": "Rs 18,000 - Rs 30,000 per acre"},
    {"crop": "Chilli", "seasons": ["Kharif", "Rabi"], "soils": ["Red Soil", "Black Soil", "Loamy Soil"], "water": "Medium", "profitability": "High", "risk": "High", "market_demand": "High", "profit": "Rs 70,000 - Rs 1,40,000 per acre", "cost": "Rs 55,000 - Rs 90,000 per acre"},
    {"crop": "Turmeric", "seasons": ["Kharif"], "soils": ["Red Soil", "Loamy Soil", "Alluvial Soil"], "water": "Medium", "profitability": "High", "risk": "Medium", "market_demand": "High", "profit": "Rs 80,000 - Rs 1,50,000 per acre", "cost": "Rs 65,000 - Rs 1,00,000 per acre"},
    {"crop": "Soybean", "seasons": ["Kharif"], "soils": ["Black Soil", "Loamy Soil"], "water": "Medium", "profitability": "Medium", "risk": "Medium", "market_demand": "Medium", "profit": "Rs 25,000 - Rs 42,000 per acre", "cost": "Rs 16,000 - Rs 26,000 per acre"},
    {"crop": "Jowar", "seasons": ["Kharif", "Rabi"], "soils": ["Black Soil", "Red Soil", "Sandy Soil"], "water": "Low", "profitability": "Medium", "risk": "Low", "market_demand": "Medium", "profit": "Rs 18,000 - Rs 35,000 per acre", "cost": "Rs 10,000 - Rs 18,000 per acre"},
    {"crop": "Bajra", "seasons": ["Kharif", "Summer"], "soils": ["Sandy Soil", "Red Soil"], "water": "Low", "profitability": "Medium", "risk": "Low", "market_demand": "Medium", "profit": "Rs 16,000 - Rs 32,000 per acre", "cost": "Rs 9,000 - Rs 16,000 per acre"},
    {"crop": "Green Gram", "seasons": ["Kharif", "Summer"], "soils": ["Red Soil", "Loamy Soil", "Sandy Soil"], "water": "Low", "profitability": "Medium", "risk": "Low", "market_demand": "High", "profit": "Rs 22,000 - Rs 40,000 per acre", "cost": "Rs 10,000 - Rs 18,000 per acre"},
    {"crop": "Black Gram", "seasons": ["Kharif", "Rabi"], "soils": ["Black Soil", "Red Soil", "Loamy Soil"], "water": "Low", "profitability": "Medium", "risk": "Low", "market_demand": "High", "profit": "Rs 24,000 - Rs 42,000 per acre", "cost": "Rs 11,000 - Rs 19,000 per acre"},
    {"crop": "Sesame", "seasons": ["Kharif", "Summer"], "soils": ["Red Soil", "Sandy Soil", "Loamy Soil"], "water": "Low", "profitability": "Medium", "risk": "Medium", "market_demand": "Medium", "profit": "Rs 20,000 - Rs 38,000 per acre", "cost": "Rs 10,000 - Rs 17,000 per acre"},
    {"crop": "Sunflower", "seasons": ["Rabi", "Summer"], "soils": ["Red Soil", "Black Soil", "Loamy Soil"], "water": "Medium", "profitability": "Medium", "risk": "Medium", "market_demand": "Medium", "profit": "Rs 24,000 - Rs 45,000 per acre", "cost": "Rs 16,000 - Rs 26,000 per acre"},
    {"crop": "Castor", "seasons": ["Kharif"], "soils": ["Red Soil", "Sandy Soil", "Black Soil"], "water": "Low", "profitability": "Medium", "risk": "Low", "market_demand": "Medium", "profit": "Rs 20,000 - Rs 36,000 per acre", "cost": "Rs 11,000 - Rs 18,000 per acre"},
    {"crop": "Sugarcane", "seasons": ["Kharif"], "soils": ["Alluvial Soil", "Clay Soil", "Loamy Soil"], "water": "High", "profitability": "High", "risk": "Medium", "market_demand": "High", "profit": "Rs 80,000 - Rs 1,60,000 per acre", "cost": "Rs 70,000 - Rs 1,10,000 per acre"},
    {"crop": "Tomato", "seasons": ["Rabi", "Summer"], "soils": ["Red Soil", "Loamy Soil", "Sandy Soil"], "water": "Medium", "profitability": "High", "risk": "High", "market_demand": "High", "profit": "Rs 60,000 - Rs 1,20,000 per acre", "cost": "Rs 45,000 - Rs 80,000 per acre"},
    {"crop": "Onion", "seasons": ["Rabi", "Summer"], "soils": ["Red Soil", "Loamy Soil", "Sandy Soil"], "water": "Medium", "profitability": "High", "risk": "Medium", "market_demand": "High", "profit": "Rs 50,000 - Rs 1,00,000 per acre", "cost": "Rs 35,000 - Rs 65,000 per acre"},
    {"crop": "Vegetables", "seasons": ["Rabi", "Summer", "Kharif"], "soils": ["Loamy Soil", "Red Soil", "Alluvial Soil"], "water": "Medium", "profitability": "High", "risk": "Medium", "market_demand": "High", "profit": "Rs 55,000 - Rs 1,30,000 per acre", "cost": "Rs 40,000 - Rs 80,000 per acre"},
    {"crop": "Flowers", "seasons": ["Rabi", "Summer"], "soils": ["Loamy Soil", "Red Soil"], "water": "Medium", "profitability": "High", "risk": "High", "market_demand": "Medium", "profit": "Rs 70,000 - Rs 1,60,000 per acre", "cost": "Rs 55,000 - Rs 1,10,000 per acre"},
    {"crop": "Sweet Lime", "seasons": ["Kharif", "Rabi"], "soils": ["Red Soil", "Loamy Soil"], "water": "Medium", "profitability": "High", "risk": "Medium", "market_demand": "High", "profit": "Rs 90,000 - Rs 1,80,000 per acre", "cost": "Rs 60,000 - Rs 1,20,000 per acre"},
]


def _district_crops(district):
    return DISTRICT_SUITABILITY.get(district, ["Paddy", "Cotton", "Maize", "Red Gram", "Bengal Gram"])


def _water_matches(crop_water, selected_water):
    return selected_water in WATER_EQUIVALENTS.get(crop_water, {crop_water})


def _water_preferred(crop_water, selected_water):
    return crop_water in WATER_PRIORITY.get(selected_water, [crop_water])


def _score_crop(crop, district, season, soil_type, water_availability, farm_size, image_insights=None):
    score = 0
    match_reasons = []

    if season in crop["seasons"]:
        score += 24
        match_reasons.append(f"Suitable in {season} season")

    if soil_type in crop["soils"]:
        score += 22
        match_reasons.append(f"Best suited for {soil_type}")

    if _water_matches(crop["water"], water_availability):
        score += 20
        match_reasons.append(f"Matches {water_availability.lower()} water availability")
    elif _water_preferred(crop["water"], water_availability):
        score += 12
        match_reasons.append(f"Can be managed with {water_availability.lower()} water")

    if crop["crop"] in _district_crops(district):
        score += 20
        match_reasons.append(f"Popular and suitable in {district} district")

    if crop["profitability"] == "High":
        score += 7
        match_reasons.append("Strong expected profitability")

    if crop["market_demand"] == "High":
        score += 5
        match_reasons.append("High market demand")

    crop_reason = CROP_REASON_DETAILS.get(crop["crop"])
    if crop_reason:
        score += 2

    if farm_size == "Below 2 Acres" and crop["risk"] in ["Low", "Very Low"]:
        score += 4
        match_reasons.append("Lower risk choice for small farms")
    elif farm_size in ["5-10 Acres", "10+ Acres"] and crop["profitability"] == "High":
        score += 3
        match_reasons.append("Scales well for larger farm size")

    if image_insights:
        inferred_soil = image_insights.get("soil_estimation")
        moisture = image_insights.get("moisture")
        if inferred_soil and inferred_soil in crop["soils"]:
            score += 5
            match_reasons.append(f"Uploaded image suggests {inferred_soil}")
        if moisture == "Adequate moisture observed" and crop["water"] in ["Medium", "High"]:
            score += 4
            match_reasons.append("Image shows useful field moisture")
        if moisture == "Dry land observed" and crop["water"] == "Low":
            score += 4
            match_reasons.append("Image indicates dry land, favoring low-water crops")

    reasons = []
    if crop_reason:
        reasons.append(crop_reason)

    for reason in match_reasons:
        if reason not in reasons:
            reasons.append(reason)
        if len(reasons) == 2:
            break

    return min(score, 100), reasons


def recommend_crops(district, season, soil_type, water_availability, farm_size, image_insights=None, limit=3):
    results = []

    for crop in CROP_MASTER:
        score, reasons = _score_crop(crop, district, season, soil_type, water_availability, farm_size, image_insights)
        if score < 25:
            continue

        results.append(
            {
                **crop,
                "score": score,
                "district_suitability": "High" if crop["crop"] in _district_crops(district) else "Moderate",
                "reasons": reasons[:2],
            }
        )

    return sorted(results, key=lambda item: item["score"], reverse=True)[:limit]


def compare_crops(crop_names):
    by_name = {crop["crop"]: crop for crop in CROP_MASTER}
    return [by_name[name] for name in crop_names if name in by_name]


def what_if_water(district, season, soil_type, farm_size, current_water, target_water, image_insights=None):
    current = recommend_crops(district, season, soil_type, current_water, farm_size, image_insights, limit=1)
    target_options = recommend_crops(district, season, soil_type, target_water, farm_size, image_insights, limit=6)
    current_crop = current[0]["crop"] if current else None
    different_target = next((crop for crop in target_options if crop["crop"] != current_crop), None)
    target = different_target or (target_options[0] if target_options else None)
    return current[0] if current else None, target

