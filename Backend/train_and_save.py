import pandas as pd
import pickle
from xgboost import XGBClassifier
from preprocessing import preprocess_data

def main():
    print("Loading data...")
    df_train = pd.read_csv('train.csv')
    
    print("Preprocessing data...")
    df_encoded, scaler, expected_columns, global_stats = preprocess_data(df_train, is_training=True)
    
    X = df_encoded.drop(columns=['Segmentation'])
    y = df_encoded['Segmentation']
    
    print("Training XGBoost Classifier...")
    model = XGBClassifier(
        use_label_encoder=False,
        eval_metric='mlogloss',
        n_estimators=100,
        max_depth=3,
        learning_rate=0.1,
        subsample=1.0,
        random_state=42
    )
    
    model.fit(X, y)
    
    print("Saving artifacts...")
    artifacts = {
        'model': model,
        'scaler': scaler,
        'expected_columns': expected_columns,
        'global_stats': global_stats
    }
    
    with open('model_artifacts.pkl', 'wb') as f:
        pickle.dump(artifacts, f)
        
    print("Training complete and artifacts saved to model_artifacts.pkl.")

if __name__ == "__main__":
    main()
