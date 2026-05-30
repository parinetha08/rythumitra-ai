import pandas as pd

class DiseaseDetector:

    def __init__(self):

        self.cotton = pd.read_csv(
            "data/diseases/cotton_diseases.csv"
        )

        self.rice = pd.read_csv(
            "data/diseases/rice_diseases.csv"
        )

        self.tomato = pd.read_csv(
            "data/diseases/tomato_diseases.csv"
        )

    def detect(self, symptoms):

        symptoms = symptoms.lower()

        all_data = pd.concat([
            self.cotton,
            self.rice,
            self.tomato
        ])

        for _, row in all_data.iterrows():

            if row["symptoms"].lower() in symptoms:

                return {
                    "disease": row["disease"],
                    "solution": row["solution"]
                }

        return {
            "disease": "Unknown",
            "solution": "Consult agricultural officer."
        }