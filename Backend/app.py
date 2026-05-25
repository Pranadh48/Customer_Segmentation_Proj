from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import pickle
import io
from preprocessing import preprocess_data

app = FastAPI(title="Multiclass Predictive API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load artifacts
print("Loading model artifacts...")
try:
    with open("model_artifacts.pkl", "rb") as f:
        artifacts = pickle.load(f)

    model = artifacts["model"]
    scaler = artifacts["scaler"]
    expected_columns = artifacts["expected_columns"]
    global_stats = artifacts["global_stats"]
except Exception as e:
    print(f"Failed to load model artifacts: {e}")
    model, scaler, expected_columns, global_stats = None, None, None, None

label_mapping = {0: 'A', 1: 'B', 2: 'C', 3: 'D'}

def make_prediction(df):
    if model is None:
        raise ValueError("Model artifacts not loaded properly.")
    try:
        # Keep original ID for the response if present
        ids = df['ID'].tolist() if 'ID' in df.columns else list(range(len(df)))
        
        processed_df = preprocess_data(
            df, 
            is_training=False, 
            expected_columns=expected_columns, 
            scaler=scaler, 
            global_stats=global_stats
        )
        preds = model.predict(processed_df)
        mapped_preds = [label_mapping.get(int(p), "Unknown") for p in preds]
        
        results = [{"ID": ids[i], "Segmentation": mapped_preds[i]} for i in range(len(preds))]
        return results
    except Exception as e:
        raise ValueError(f"Error during preprocessing or prediction: {str(e)}")

@app.post("/predict/json")
async def predict_json(payload: list[dict]):
    """
    Accepts JSON data like:
    [
        {"ID": 1, "Gender": "Male", "Age": 22, ...},
        ...
    ]
    """
    try:
        df = pd.DataFrame(payload)
        predictions = make_prediction(df)
        return {"predictions": predictions}
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/predict/csv")
async def predict_csv(file: UploadFile = File(...)):
    """
    Accepts a CSV file upload.
    """
    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="File must be a CSV")
        
    try:
        contents = await file.read()
        df = pd.read_csv(io.BytesIO(contents))
        predictions = make_prediction(df)
        return {"predictions": predictions}
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)
