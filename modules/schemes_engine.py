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

LAND_OPTIONS = [
    "Landless / Tenant",
    "Below 1 acre",
    "1-2 acres",
    "2-5 acres",
    "5-10 acres",
    "Above 10 acres",
]

FARMER_CATEGORIES = [
    "Small Farmer",
    "Marginal Farmer",
    "Tenant Farmer",
    "Women Farmer",
    "SC/ST Farmer",
    "General Farmer",
    "FPO / Farmer Group",
]

CROP_TYPES = [
    "Paddy",
    "Cotton",
    "Maize",
    "Chilli",
    "Turmeric",
    "Pulses",
    "Oilseeds",
    "Vegetables",
    "Horticulture",
    "Dairy / Livestock",
]

WATER_SOURCES = [
    "Rainfed",
    "Borewell",
    "Canal",
    "Drip Irrigation",
    "Sprinkler Irrigation",
    "Tank / Pond",
    "No assured water",
]

ACTIVITIES = [
    "Crop Cultivation",
    "Irrigation Improvement",
    "Crop Insurance",
    "Farm Machinery",
    "Dairy / Livestock",
    "FPO / Group Farming",
    "Organic / Natural Farming",
]

INCOME_OPTIONS = [
    "Below Rs 50,000",
    "Rs 50,000 - Rs 1,00,000",
    "Rs 1,00,000 - Rs 2,50,000",
    "Above Rs 2,50,000",
]

SCHEMES = [
    {
        "name": "PM-KISAN Samman Nidhi",
        "government_type": "Central",
        "benefits": "రైతు కుటుంబానికి సంవత్సరానికి Rs 6,000 DBT ద్వారా మూడు విడతల్లో జమ.",
        "financial_assistance": "Rs 2,000 చొప్పున 3 విడతలు, మొత్తం Rs 6,000/year.",
        "documents": "ఆధార్, భూమి పాస్‌బుక్/పట్టాదారు పాస్‌బుక్, బ్యాంక్ పాస్‌బుక్, మొబైల్ నంబర్, e-KYC.",
        "apply": "pmkisan.gov.in లో Farmers Corner ద్వారా లేదా మీ మండల వ్యవసాయ అధికారి/CSC వద్ద దరఖాస్తు చేయండి.",
        "website": "https://pmkisan.gov.in/",
        "telugu": "భూమి ఉన్న రైతులకు నేరుగా ఆదాయ సహాయం అందించే కేంద్ర పథకం.",
        "keywords": ["Crop Cultivation"],
        "land_required": True,
        "tenant_allowed": False,
        "small_bonus": True,
    },
    {
        "name": "PM Fasal Bima Yojana (PMFBY)",
        "government_type": "Central",
        "benefits": "ప్రకృతి వైపరీత్యాలు, అధిక వర్షం, ఎండ, పురుగు/వ్యాధి వల్ల పంట నష్టం అయితే బీమా రక్షణ.",
        "financial_assistance": "నోటిఫైడ్ పంటకు తక్కువ రైతు ప్రీమియం; మిగిలిన ప్రీమియం ప్రభుత్వ సబ్సిడీ.",
        "documents": "ఆధార్, బ్యాంక్ ఖాతా, భూమి/కౌలు పత్రాలు, పంట వివరాలు, విత్తన తేదీ, మొబైల్ నంబర్.",
        "apply": "pmfby.gov.in, బ్యాంక్, CSC లేదా వ్యవసాయ శాఖ ద్వారా సీజన్ గడువు లోపు నమోదు.",
        "website": "https://pmfby.gov.in/",
        "telugu": "పంట నష్టం ప్రమాదం ఎక్కువగా ఉన్న రైతులకు ముఖ్యమైన పంట బీమా.",
        "keywords": ["Crop Insurance", "Crop Cultivation"],
        "tenant_allowed": True,
        "rainfed_bonus": True,
    },
    {
        "name": "Kisan Credit Card (KCC)",
        "government_type": "Central",
        "benefits": "విత్తనాలు, ఎరువులు, కూలీలు, పంట ఖర్చులకు తక్కువ వడ్డీతో పంట రుణం.",
        "financial_assistance": "బ్యాంక్ అంచనాల ప్రకారం పంట రుణ పరిమితి; సమయానికి చెల్లిస్తే వడ్డీ రాయితీ లభించవచ్చు.",
        "documents": "ఆధార్, భూమి/కౌలు పత్రాలు, బ్యాంక్ ఖాతా, పాస్‌పోర్ట్ ఫోటో, పంట వివరాలు.",
        "apply": "మీ బ్యాంక్ శాఖ, సహకార బ్యాంక్ లేదా PM-KISAN పోర్టల్‌లో KCC form ద్వారా దరఖాస్తు.",
        "website": "https://pmkisan.gov.in/",
        "telugu": "సీజన్ మొదట్లో పెట్టుబడి అవసరం ఉన్న రైతులకు వేగంగా రుణ సౌకర్యం.",
        "keywords": ["Crop Cultivation", "Dairy / Livestock"],
        "tenant_allowed": True,
        "low_income_bonus": True,
    },
    {
        "name": "PMKSY - Per Drop More Crop",
        "government_type": "Central",
        "benefits": "డ్రిప్/స్ప్రింక్లర్ ద్వారా నీటి ఆదా, దిగుబడి మెరుగుదల, నీటి కొరత తగ్గింపు.",
        "financial_assistance": "మైక్రో ఇరిగేషన్ పరికరాలపై కేంద్ర/రాష్ట్ర మార్గదర్శకాల ప్రకారం సబ్సిడీ.",
        "documents": "ఆధార్, భూమి పత్రాలు, బ్యాంక్ ఖాతా, నీటి వనరు వివరాలు, కొటేషన్/సప్లయర్ వివరాలు.",
        "apply": "వ్యవసాయ/ఉద్యాన శాఖ లేదా PMKSY సంబంధిత రాష్ట్ర పోర్టల్/మండల కార్యాలయం ద్వారా.",
        "website": "https://pmksy.mowr.gov.in/",
        "telugu": "బోర్‌వెల్ లేదా నీటి కొరత ఉన్న రైతులకు నీటిని ఆదా చేసే మంచి పథకం.",
        "keywords": ["Irrigation Improvement", "Horticulture"],
        "water_bonus": True,
    },
    {
        "name": "Telangana Rythu Bharosa",
        "government_type": "State",
        "benefits": "వ్యవసాయ పెట్టుబడి కోసం తెలంగాణ రైతులకు రాష్ట్ర ప్రభుత్వం నుండి ఆర్థిక సహాయం.",
        "financial_assistance": "ప్రస్తుత రాష్ట్ర మార్గదర్శకాల ప్రకారం ఎకరాకు/సీజన్‌కు పెట్టుబడి సహాయం.",
        "documents": "ఆధార్, పట్టాదారు పాస్‌బుక్, బ్యాంక్ ఖాతా, మొబైల్ నంబర్, పంట/భూమి వివరాలు.",
        "apply": "rythubharosa.telangana.gov.in లేదా గ్రామ/మండల వ్యవసాయ కార్యాలయం ద్వారా వివరాలు తనిఖీ చేయండి.",
        "website": "https://www.rythubharosa.telangana.gov.in/",
        "telugu": "తెలంగాణలో భూమి ఉన్న రైతులకు పంట పెట్టుబడి సహాయం కోసం అత్యంత సంబంధిత పథకం.",
        "keywords": ["Crop Cultivation"],
        "land_required": True,
        "tenant_allowed": False,
        "state_only": True,
    },
    {
        "name": "Telangana Rythu Bima",
        "government_type": "State",
        "benefits": "రైతు మరణించినప్పుడు కుటుంబానికి సామాజిక భద్రతగా బీమా రక్షణ.",
        "financial_assistance": "నామినీకి సాధారణంగా Rs 5 లక్షల గ్రూప్ లైఫ్ ఇన్సూరెన్స్ ప్రయోజనం.",
        "documents": "ఆధార్, భూమి పాస్‌బుక్, నామినీ వివరాలు, బ్యాంక్ వివరాలు, మరణ ధ్రువపత్రం క్లెయిమ్ సమయంలో.",
        "apply": "గ్రామ/మండల వ్యవసాయ అధికారి ద్వారా నమోదు మరియు నామినీ వివరాలు ధృవీకరణ.",
        "website": "https://www.rythubharosa.telangana.gov.in/",
        "telugu": "రైతు కుటుంబానికి భద్రత ఇచ్చే తెలంగాణ రాష్ట్ర బీమా పథకం.",
        "keywords": ["Crop Cultivation", "Dairy / Livestock"],
        "land_required": True,
        "state_only": True,
    },
    {
        "name": "Telangana Farm Mechanization Scheme",
        "government_type": "State",
        "benefits": "ట్రాక్టర్ ఉపకరణాలు, పవర్ వీడర్, స్ప్రేయర్, ఇతర యంత్రాల ద్వారా కూలీ ఖర్చు తగ్గింపు.",
        "financial_assistance": "అర్హత మరియు పరికరం ఆధారంగా యంత్రాలపై సబ్సిడీ.",
        "documents": "ఆధార్, భూమి/రైతు వివరాలు, బ్యాంక్ ఖాతా, కుల ధ్రువపత్రం అవసరమైతే, యంత్రం కొటేషన్.",
        "apply": "మండల వ్యవసాయ అధికారి/జిల్లా వ్యవసాయ శాఖ కార్యాలయం ద్వారా దరఖాస్తు.",
        "website": "https://mgov.telangana.gov.in/FarmMechGuide.html",
        "telugu": "యంత్రాలు కొనాలనుకునే రైతులు లేదా రైతు గ్రూపులకు ఉపయోగకరమైన పథకం.",
        "keywords": ["Farm Machinery", "FPO / Group Farming"],
        "group_bonus": True,
        "state_only": True,
    },
    {
        "name": "Formation and Promotion of FPOs",
        "government_type": "Central",
        "benefits": "రైతు ఉత్పత్తిదారుల సంస్థల ద్వారా మార్కెటింగ్, నిల్వ, ప్రాసెసింగ్, ఇన్‌పుట్ కొనుగోలు బలపడుతుంది.",
        "financial_assistance": "FPOలకు ఈక్విటీ గ్రాంట్/క్రెడిట్ గ్యారంటీ వంటి సహాయం మార్గదర్శకాల ప్రకారం.",
        "documents": "రైతు సభ్యుల వివరాలు, ఆధార్, బ్యాంక్ ఖాతా, FPO registration documents, PAN.",
        "apply": "NABARD/SFAC/రాష్ట్ర వ్యవసాయ శాఖ ద్వారా FPO ప్రమోటింగ్ సంస్థలను సంప్రదించండి.",
        "website": "https://www.enam.gov.in/",
        "telugu": "గ్రూపుగా అమ్మకం లేదా కొనుగోలు చేసే రైతులకు దీర్ఘకాల ఆదాయం పెంచే మార్గం.",
        "keywords": ["FPO / Group Farming"],
        "group_bonus": True,
        "tenant_allowed": True,
    },
]


def _land_acres(land):
    mapping = {
        "Landless / Tenant": 0,
        "Below 1 acre": 0.75,
        "1-2 acres": 1.5,
        "2-5 acres": 3.5,
        "5-10 acres": 7,
        "Above 10 acres": 12,
    }
    return mapping.get(land, 0)


def _priority(score):
    if score >= 80:
        return "High"
    if score >= 60:
        return "Medium"
    return "Low"


def _score_scheme(scheme, profile):
    score = 45
    reasons = []
    land_acres = _land_acres(profile["land"])
    category = profile["category"]
    activity = profile["activity"]
    water = profile["water"]
    income = profile["income"]
    state = profile["state"].lower()

    if scheme.get("state_only") and state != "telangana":
        return 20, ["ఈ పథకం ప్రధానంగా తెలంగాణ రాష్ట్ర రైతుల కోసం."]

    if scheme.get("land_required") and land_acres == 0:
        score -= 30
        reasons.append("భూమి యాజమాన్య పత్రాలు అవసరం కావచ్చు.")
    elif scheme.get("land_required"):
        score += 18
        reasons.append("భూమి వివరాలు ఉన్న రైతు కాబట్టి పథకానికి బాగా సరిపోతుంది.")

    if activity in scheme["keywords"]:
        score += 18
        reasons.append(f"మీ ప్రధాన కార్యకలాపం {activity} ఈ పథకానికి నేరుగా సరిపోతుంది.")

    if profile["crop"] in ["Paddy", "Cotton", "Maize", "Chilli", "Turmeric", "Pulses", "Oilseeds"]:
        if scheme["name"] in ["PM Fasal Bima Yojana (PMFBY)", "Kisan Credit Card (KCC)", "PM-KISAN Samman Nidhi"]:
            score += 10
            reasons.append(f"{profile['crop']} పంటకు పెట్టుబడి/బీమా సహాయం ఉపయోగపడుతుంది.")

    if scheme.get("small_bonus") and land_acres <= 2 and land_acres > 0:
        score += 10
        reasons.append("చిన్న/సన్నకారు రైతు కాబట్టి ఆదాయ సహాయం ప్రాధాన్యం ఎక్కువ.")

    if scheme.get("low_income_bonus") and income in ["Below Rs 50,000", "Rs 50,000 - Rs 1,00,000"]:
        score += 10
        reasons.append("తక్కువ ఆదాయం ఉన్న రైతుకు తక్కువ వడ్డీ రుణం ఉపయోగపడుతుంది.")

    if scheme.get("rainfed_bonus") and water in ["Rainfed", "No assured water"]:
        score += 12
        reasons.append("వర్షాధార పంటలో నష్టం ప్రమాదం ఎక్కువ కాబట్టి బీమా ముఖ్యం.")

    if scheme.get("water_bonus") and water in ["Borewell", "Drip Irrigation", "Sprinkler Irrigation", "No assured water"]:
        score += 16
        reasons.append("నీటి వనరు పరిమితంగా ఉండటం వల్ల మైక్రో ఇరిగేషన్ ఉపయోగకరం.")

    if scheme.get("group_bonus") and category == "FPO / Farmer Group":
        score += 18
        reasons.append("రైతు గ్రూప్/FPOగా దరఖాస్తు చేస్తే అమలు సులభం.")

    if category in ["SC/ST Farmer", "Women Farmer"] and scheme["government_type"] == "State":
        score += 6
        reasons.append("ప్రాధాన్య వర్గాలకు రాష్ట్ర పథకాల్లో అదనపు ప్రాధాన్యం ఉండవచ్చు.")

    if category == "Tenant Farmer" and not scheme.get("tenant_allowed", False):
        score -= 18
        reasons.append("కౌలు రైతులకు ఈ పథకంలో భూమి పత్రాల కారణంగా పరిమితి ఉండవచ్చు.")

    if not reasons:
        reasons.append("మీ రైతు ప్రొఫైల్‌కు సాధారణంగా ఉపయోగపడే పథకం.")

    return max(0, min(score, 100)), reasons[:2]


def recommend_schemes(profile):
    results = []
    for scheme in SCHEMES:
        score, reasons = _score_scheme(scheme, profile)
        results.append(
            {
                "Scheme Name": scheme["name"],
                "Government Type": scheme["government_type"],
                "Eligibility Score (%)": score,
                "Why it matches the farmer": " ".join(reasons),
                "Key Benefits": scheme["benefits"],
                "Financial Assistance/Subsidy": scheme["financial_assistance"],
                "Required Documents": scheme["documents"],
                "How to Apply": scheme["apply"],
                "Official Website": scheme["website"],
                "Priority Level": _priority(score),
                "Simple Telugu Explanation": scheme["telugu"],
            }
        )

    return sorted(results, key=lambda item: item["Eligibility Score (%)"], reverse=True)


def summarize_recommendations(recommendations, profile):
    top_three = recommendations[:3]
    expected_benefits = [
        "పంట పెట్టుబడి కోసం నేరుగా ఆర్థిక సహాయం పొందే అవకాశం.",
        "పంట నష్టం, నీటి సమస్య, మార్కెట్ ఒత్తిడి వంటి ప్రమాదాలను తగ్గించే సహాయం.",
        "బ్యాంక్ రుణం, బీమా, సబ్సిడీ ద్వారా సాగు ఖర్చు తగ్గే అవకాశం.",
    ]
    deadlines = [
        "PMFBY పంట బీమా గడువులు సీజన్ మరియు నోటిఫైడ్ పంట ఆధారంగా మారుతాయి.",
        "PM-KISAN కోసం e-KYC మరియు Aadhaar-bank linking పూర్తి చేసి ఉంచాలి.",
        "రాష్ట్ర సబ్సిడీ పథకాలకు జిల్లా/మండల వ్యవసాయ కార్యాలయంలో తాజా గడువులు నిర్ధారించాలి.",
    ]
    telugu_summary = (
        f"{profile['district']} జిల్లాలో {profile['crop']} సాగు చేస్తున్న రైతుకు "
        f"{top_three[0]['Scheme Name']} అత్యంత ప్రాధాన్యమైన పథకం. "
        "భూమి పత్రాలు, ఆధార్, బ్యాంక్ ఖాతా సిద్ధంగా ఉంచితే దరఖాస్తు వేగంగా పూర్తి అవుతుంది."
    )
    return top_three, expected_benefits, deadlines, telugu_summary
