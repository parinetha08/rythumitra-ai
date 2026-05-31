import pandas as pd
import os

class DiseaseDetector:
    def __init__(self):
        """
        Initializes datasets for crop diseases. Uses safe fallbacks if files don't exist yet.
        """
        # Define paths cleanly
        base_path = "data/diseases"
        
        # Load CSVs safely using helper function
        self.cotton = self._load_csv(os.path.join(base_path, "cotton_diseases.csv"))
        self.rice = self._load_csv(os.path.join(base_path, "rice_diseases.csv"))
        self.tomato = self._load_csv(os.path.join(base_path, "tomato_diseases.csv"))

    def _load_csv(self, path):
        """Helper to load CSV safely or return an empty DataFrame with columns if missing"""
        if os.path.exists(path):
            return pd.read_csv(path)
        # Fallback structural DataFrame so code doesn't crash during early testing
        return pd.DataFrame(columns=["disease", "symptoms", "solution"])

    def detect(self, symptoms_query):
        """
        Matches user symptoms against database entries.
        """
        if not symptoms_query:
            return {"disease": "Unknown", "solution": "Consult agricultural officer."}

        symptoms_query = str(symptoms_query).lower().strip()

        # Combine your crop data tables together
        frames = [self.cotton, self.rice, self.tomato]
        all_data = pd.concat([df for df in frames if not df.empty], ignore_index=True)

        if all_data.empty:
            return {"disease": "Database Empty", "solution": "Disease CSV data files are missing or empty."}

        # Scan and match keywords
        for _, row in all_data.iterrows():
            # Drop empty rows or non-string descriptions
            if pd.isna(row["symptoms"]) or pd.isna(row["disease"]):
                continue
                
            db_symptom = str(row["symptoms"]).lower()
            
            # Match: checks if the database keyword/symptom is mentioned in the farmer's query
            if db_symptom in symptoms_query or any(word in symptoms_query for word in db_symptom.split(',')):
                return {
                    "disease": row["disease"],
                    "solution": row["solution"] if not pd.isna(row["solution"]) else "Apply recommended pesticide."
                }

        return {
            "disease": "Unknown",
            "solution": "Consult agricultural officer."
        }