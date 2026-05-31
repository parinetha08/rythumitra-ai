import pandas as pd

def load_csv(path):
    return pd.read_csv(path)

def success_response(data):
    return {
        "status": "success",
        "data": data
    }

def error_response(message):
    return {
        "status": "error",
        "message": message
    }