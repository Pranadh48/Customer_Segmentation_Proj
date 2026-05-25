import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler

def preprocess_data(df, is_training=False, expected_columns=None, scaler=None, global_stats=None):
    df_encoded = df.copy()
    if 'ID' in df_encoded.columns:
        df_encoded = df_encoded.drop(columns=['ID'])
    
    if 'Segmentation' in df_encoded.columns and not is_training:
        df_encoded = df_encoded.drop(columns=['Segmentation'])
    
    # 1. Fill missing values
    if is_training:
        global_stats = {
            'Work_Experience_median': df_encoded['Work_Experience'].median(),
            'Family_Size_mean': df_encoded['Family_Size'].mean(),
            'Ever_Married_mode': df_encoded['Ever_Married'].mode()[0] if not df_encoded['Ever_Married'].mode().empty else 'No',
            'Graduated_mode': df_encoded['Graduated'].mode()[0] if not df_encoded['Graduated'].mode().empty else 'No',
            'Var_1_mode': df_encoded['Var_1'].mode()[0] if not df_encoded['Var_1'].mode().empty else 'Cat_6'
        }
    
    if len(df_encoded) > 1:
        df_encoded['Work_Experience'] = df_encoded.groupby(['Age', 'Graduated', 'Profession'])['Work_Experience'].transform(lambda x: x.fillna(x.median() if not x.isnull().all() else np.nan))
        df_encoded['Family_Size'] = df_encoded.groupby(['Age', 'Ever_Married'])['Family_Size'].transform(lambda x: x.fillna(x.median() if not x.isnull().all() else np.nan))
    
    df_encoded['Work_Experience'] = df_encoded['Work_Experience'].fillna(global_stats['Work_Experience_median'])
    df_encoded['Family_Size'] = df_encoded['Family_Size'].fillna(global_stats['Family_Size_mean'])
    df_encoded['Ever_Married'] = df_encoded['Ever_Married'].fillna(global_stats['Ever_Married_mode'])
    df_encoded['Graduated'] = df_encoded['Graduated'].fillna(global_stats['Graduated_mode'])
    df_encoded['Profession'] = df_encoded['Profession'].fillna('Other')
    df_encoded['Var_1'] = df_encoded['Var_1'].fillna(global_stats['Var_1_mode'])

    # 2. Encoding
    df_encoded = pd.get_dummies(df_encoded, prefix='Gender', columns=['Gender'], drop_first=True)
    df_encoded = pd.get_dummies(df_encoded, prefix='Ever_Married', columns=['Ever_Married'], drop_first=True)
    df_encoded = pd.get_dummies(df_encoded, prefix='Graduated', columns=['Graduated'], drop_first=True)
    
    df_encoded.loc[df_encoded['Spending_Score'] == 'Low', 'Spending_Score'] = 1
    df_encoded.loc[df_encoded['Spending_Score'] == 'Average', 'Spending_Score'] = 2
    df_encoded.loc[df_encoded['Spending_Score'] == 'High', 'Spending_Score'] = 3
    df_encoded['Spending_Score'] = df_encoded['Spending_Score'].astype('int')
    
    df_encoded['Var_1'] = df_encoded['Var_1'].apply(lambda x: str(x)[-1] if pd.notnull(x) else 6)
    df_encoded['Var_1'] = df_encoded['Var_1'].astype('int')
    df_encoded = pd.get_dummies(df_encoded, columns=['Profession'])

    # 3. New Features
    df_encoded['Age_Work_Experience_Ratio'] = df_encoded['Age'] / (df_encoded['Work_Experience'] + 1)
    df_encoded['Family_Size_Age_Ratio'] = df_encoded['Family_Size'] / (df_encoded['Age'] + 1)
    df_encoded['Age_Spending_Interaction'] = df_encoded['Age'] * df_encoded['Spending_Score']

    # 4. Filter columns and scale
    cols_to_scale = ['Age', 'Work_Experience', 'Family_Size', 'Age_Work_Experience_Ratio', 'Family_Size_Age_Ratio', 'Age_Spending_Interaction', 'Spending_Score', 'Var_1']
    
    if is_training:
        scaler = MinMaxScaler()
        # Ensure Segmentation is not in expected columns
        target = None
        if 'Segmentation' in df_encoded.columns:
            target = df_encoded['Segmentation']
            df_encoded = df_encoded.drop(columns=['Segmentation'])
            
        df_encoded[cols_to_scale] = scaler.fit_transform(df_encoded[cols_to_scale])
        expected_columns = df_encoded.columns.tolist()
        
        if target is not None:
            # Map target to int
            target = target.map({'A': 0, 'B': 1, 'C': 2, 'D': 3})
            df_encoded['Segmentation'] = target
            
        return df_encoded, scaler, expected_columns, global_stats
    else:
        # Align columns for inference
        if expected_columns is not None:
            for col in expected_columns:
                if col not in df_encoded.columns:
                    df_encoded[col] = 0
            df_encoded = df_encoded[expected_columns]
            
        if scaler:
            df_encoded[cols_to_scale] = scaler.transform(df_encoded[cols_to_scale])
        return df_encoded
