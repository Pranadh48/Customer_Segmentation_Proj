# This Python 3 environment comes with many helpful analytics libraries installed
# It is defined by the kaggle/python Docker image: https://github.com/kaggle/docker-python
# For example, here's several helpful packages to load

import numpy as np # linear algebra
import pandas as pd # data processing, CSV file I/O (e.g. pd.read_csv)
import seaborn as sns
import matplotlib.pyplot as plt

# Input data files are available in the read-only "../input/" directory
# For example, running this (by clicking run or pressing Shift+Enter) will list all files under the input directory

import os
for dirname, _, filenames in os.walk('/kaggle/input'):
    for filename in filenames:
        print(os.path.join(dirname, filename))

# You can write up to 20GB to the current directory (/kaggle/working/) that gets preserved as output when you create a version using "Save & Run All" 
# You can also write temporary files to /kaggle/temp/, but they won't be saved outside of the current session

df_train = pd.DataFrame(pd.read_csv('/kaggle/input/customer-segmentation/train.csv'))
df_test = pd.DataFrame(pd.read_csv('/kaggle/input/customer-segmentation/test.csv'))
df_train

df_test

df_train.info()

categorical_columns = df_train.select_dtypes(include=['object', 'category']).columns

for col in categorical_columns:
    unique_values = df_train[col].unique()
    print(f"Column: {col}")
    print(f"Unique Values: {unique_values}")
    print("-" * 50)

df_train.duplicated().sum()

df_test.duplicated().sum()

df_train.isnull().any()

df_test.isnull().any()

df_train.isnull().sum()

df_test.isnull().sum()

df_train.describe().T

# 1. Distribution of target variable 'Segmentation'
plt.figure(figsize=(8, 6))
sns.countplot(x='Segmentation', data=df_train, palette='pastel')
plt.title('Distribution of Target Variable: Segmentation')
plt.xlabel('Segmentation')
plt.ylabel('Count')
plt.show()

# 3. Distribution of Age
plt.figure(figsize=(8, 6))
sns.histplot(df_train['Age'], kde=True, bins=30, color='green')
plt.title('Age Distribution')
plt.xlabel('Age')
plt.ylabel('Frequency')
plt.show()

# 7. Boxplot of Age by Segmentation
plt.figure(figsize=(8, 6))
sns.boxplot(x='Segmentation', y='Age', data=df_train, palette='Set3')
plt.title('Age Distribution by Segmentation')
plt.xlabel('Segmentation')
plt.ylabel('Age')
plt.show()

# 3. Distribution of Work_Experience
plt.figure(figsize=(8, 6))
sns.histplot(df_train['Work_Experience'], kde=True, bins=30, color='skyblue')
plt.title('Work_Experience Distribution')
plt.xlabel('Work_Experience')
plt.ylabel('Frequency')
plt.show()

# 2. Distribution of Work_Experience vs Segmentation
plt.figure(figsize=(10, 6))
sns.countplot(x='Work_Experience', data=df_train, palette='muted', hue='Segmentation')
plt.title('Work_Experience Distribution across Segmentation')
plt.xlabel('Work_Experience')
plt.ylabel('Count')
plt.legend(title='Segmentation')
plt.show()

fig, axes = plt.subplots(1, 2, figsize=(20, 10))

# Plot pertama: Age vs Work_Experience by Graduated
sns.scatterplot(x='Age', y='Work_Experience', hue='Graduated', data=df_train, alpha=0.7, ax=axes[0])
axes[0].set_title('Work_Experience vs Age by Graduated', fontsize=14)
axes[0].set_xlabel('Age', fontsize=12)
axes[0].set_ylabel('Work_Experience', fontsize=12)
axes[0].legend(title='Graduated')

# Plot kedua: Age vs Work_Experience by Profession
sns.scatterplot(x='Age', y='Work_Experience', hue='Profession', data=df_train, alpha=0.7, ax=axes[1], palette='tab10')
axes[1].set_title('Work_Experience vs Age by Profession', fontsize=14)
axes[1].set_xlabel('Age', fontsize=12)
axes[1].set_ylabel('Work_Experience', fontsize=12)
axes[1].legend(title='Profession', bbox_to_anchor=(1.05, 1), loc='upper left')

# Menambahkan sedikit spasi di antara plot
plt.tight_layout()
plt.show()

# 3. Distribution of Family_Size
plt.figure(figsize=(8, 6))
sns.histplot(df_train['Family_Size'], kde=True, bins=30, color='skyblue')
plt.title('Family_Size Distribution')
plt.xlabel('Family_Size')
plt.ylabel('Frequency')
plt.show()

# 2. Distribution of Family_Size vs Segmentation
plt.figure(figsize=(10, 6))
sns.countplot(x='Family_Size', data=df_train, palette='muted', hue='Segmentation')
plt.title('Family_Size Distribution across Segmentation')
plt.xlabel('Family_Size')
plt.ylabel('Count')
plt.legend(title='Segmentation')
plt.show()

plt.figure(figsize=(10, 6))
sns.scatterplot(x='Age', y='Family_Size', hue='Ever_Married', data=df_train, alpha=0.7)
plt.title('Family_Size vs Age by Ever_Married', fontsize=14)
plt.xlabel('Age')
plt.ylabel('Family_Size')
plt.legend(title='Ever_Married')
plt.show()

sns.pairplot(df_train[['Age', 'Work_Experience', 'Family_Size']], diag_kind='kde', plot_kws={'alpha': 0.5})
plt.suptitle('Scatter Plot Matrix for Numeric', y=1.02, fontsize=16)
plt.show()

# 6. Correlation heatmap (numerical data only)
corr = df_train[['Age', 'Work_Experience', 'Family_Size']].corr()
plt.figure(figsize=(8, 6))
sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f")
plt.title('Correlation Heatmap of Numerical Features')
plt.show()

# 3. Distribution of Spending Score
plt.figure(figsize=(8, 6))
sns.histplot(df_train['Spending_Score'], bins=30, color='skyblue')
plt.title('Spending Score Distribution')
plt.xlabel('Spending Score')
plt.ylabel('Frequency')
plt.show()

# 5. Spending Score vs Segmentation
plt.figure(figsize=(8, 6))
sns.countplot(x='Spending_Score', data=df_train, palette='muted', hue='Segmentation')
plt.title('Spending Score Distribution across Segmentation')
plt.xlabel('Spending Score')
plt.ylabel('Count')
plt.legend(title='Segmentation')
plt.show()

# 2. Distribution of Gender
plt.figure(figsize=(8, 6))
sns.countplot(x='Gender', data=df_train, palette='muted', hue='Segmentation')
plt.title('Gender Distribution across Segmentation')
plt.xlabel('Gender')
plt.ylabel('Count')
plt.legend(title='Segmentation')
plt.show()

# 2. Distribution of Profession
plt.figure(figsize=(10, 6))
sns.countplot(x='Profession', data=df_train, palette='muted', hue='Segmentation')
plt.title('Profession Distribution across Segmentation')
plt.xlabel('Profession')
plt.ylabel('Count')
plt.legend(title='Segmentation')
plt.show()

# 2. Distribution of Var_1
plt.figure(figsize=(10, 6))
sns.countplot(x='Var_1', data=df_train, palette='muted', hue='Segmentation')
plt.title('Var_1 Distribution across Segmentation')
plt.xlabel('Var_1')
plt.ylabel('Count')
plt.legend(title='Segmentation')
plt.show()

# 2. Distribution of Graduated
plt.figure(figsize=(10, 6))
sns.countplot(x='Graduated', data=df_train, palette='muted', hue='Segmentation')
plt.title('Graduated Distribution across Segmentation')
plt.xlabel('Graduated')
plt.ylabel('Count')
plt.legend(title='Segmentation')
plt.show()

# 2. Distribution of Ever_Married
plt.figure(figsize=(10, 6))
sns.countplot(x='Ever_Married', data=df_train, palette='muted', hue='Segmentation')
plt.title('Ever_Married Distribution across Segmentation')
plt.xlabel('Ever_Married')
plt.ylabel('Count')
plt.legend(title='Segmentation')
plt.show()

# 4. Missing values heatmap
plt.figure(figsize=(12, 6))
sns.heatmap(df_train.isnull(), cbar=False, cmap='viridis', yticklabels=False)
plt.title('Missing Values Heatmap')
plt.show()

# Calculate skewness for Family_Size and Work_Experience
family_size_skewness = df_train['Family_Size'].skew(skipna=True)
work_experience_skewness = df_train['Work_Experience'].skew(skipna=True)

print("Skewness of Family_Size:", family_size_skewness)
print("Skewness of Work_Experience:", work_experience_skewness)

df_train['Work_Experience'] = df_train.groupby(['Age', 'Graduated', 'Profession'])['Work_Experience'].transform(lambda x: x.fillna(x.median()))
df_train['Work_Experience'].fillna(df_train['Work_Experience'].median(), inplace=True)

df_train['Family_Size'] = df_train.groupby(['Age', 'Ever_Married'])['Family_Size'].transform(lambda x: x.fillna(x.median()))
df_train['Family_Size'].fillna(df_train['Family_Size'].mean(), inplace=True)

df_train['Ever_Married'].fillna(df_train['Ever_Married'].mode()[0], inplace=True)

df_train['Graduated'].fillna(df_train['Graduated'].mode()[0], inplace=True)

df_train['Profession'].fillna('Other', inplace=True)

df_train['Var_1'] = df_train.groupby(['Gender', 'Ever_Married', 'Age', 'Graduated','Profession','Work_Experience', 'Spending_Score','Family_Size'])['Var_1'].transform(lambda x: x.fillna(x.mode()[0] if not x.mode().empty else df_train['Var_1'].mode()[0]))

df_train.isnull().any()

df_train

df_test['Work_Experience'] = df_test.groupby(['Age', 'Graduated', 'Profession'])['Work_Experience'].transform(lambda x: x.fillna(x.median()))
df_test['Work_Experience'].fillna(df_test['Work_Experience'].median(), inplace=True)

df_test['Family_Size'] = df_test.groupby(['Age', 'Ever_Married'])['Family_Size'].transform(lambda x: x.fillna(x.median()))
df_test['Family_Size'].fillna(df_test['Family_Size'].mean(), inplace=True)

df_test['Ever_Married'].fillna(df_test['Ever_Married'].mode()[0], inplace=True)

df_test['Graduated'].fillna(df_test['Graduated'].mode()[0], inplace=True)

df_test['Profession'].fillna('Other', inplace=True)

df_test['Var_1'] = df_test.groupby(['Gender', 'Ever_Married', 'Age', 'Graduated','Profession','Work_Experience', 'Spending_Score','Family_Size'])['Var_1'].transform(lambda x: x.fillna(x.mode()[0] if not x.mode().empty else df_test['Var_1'].mode()[0]))

df_test.isnull().any()

df_test

from sklearn.preprocessing import LabelEncoder
le = LabelEncoder()

df_encoded = df_train.drop(columns=['ID'])
df_test_encoded = df_test.drop(columns=['ID'])

# categorical df_train
df_encoded = pd.get_dummies(df_encoded,prefix='Gender',columns=['Gender'],drop_first=True)
df_encoded = pd.get_dummies(df_encoded,prefix='Ever_Married',columns=['Ever_Married'],drop_first=True)
df_encoded = pd.get_dummies(df_encoded,prefix='Graduated',columns=['Graduated'],drop_first=True)
df_encoded.loc[df_encoded['Spending_Score']=='Low','Spending_Score']=1
df_encoded.loc[df_encoded['Spending_Score']=='Average','Spending_Score']=2
df_encoded.loc[df_encoded['Spending_Score']=='High','Spending_Score']=3
df_encoded['Spending_Score']=df_encoded['Spending_Score'].astype('int')
df_encoded['Var_1']=df_encoded['Var_1'].apply(lambda x:x[-1])
df_encoded['Var_1']=df_encoded['Var_1'].astype('int')
df_encoded = pd.get_dummies(df_encoded, columns=['Profession'])
# df_encoded['Profession'] = le.fit_transform(df_encoded['Profession'])


# categorical df_test
df_test_encoded = pd.get_dummies(df_test_encoded,prefix='Gender',columns=['Gender'],drop_first=True)
df_test_encoded = pd.get_dummies(df_test_encoded,prefix='Ever_Married',columns=['Ever_Married'],drop_first=True)
df_test_encoded = pd.get_dummies(df_test_encoded,prefix='Graduated',columns=['Graduated'],drop_first=True)
df_test_encoded.loc[df_test_encoded['Spending_Score']=='Low','Spending_Score']=1
df_test_encoded.loc[df_test_encoded['Spending_Score']=='Average','Spending_Score']=2
df_test_encoded.loc[df_test_encoded['Spending_Score']=='High','Spending_Score']=3
df_test_encoded['Spending_Score']=df_test_encoded['Spending_Score'].astype('int')
df_test_encoded['Var_1']=df_test_encoded['Var_1'].apply(lambda x:x[-1])
df_test_encoded['Var_1']=df_test_encoded['Var_1'].astype('int')
df_test_encoded = pd.get_dummies(df_test_encoded, columns=['Profession'])
# df_test_encoded['Profession'] = le.fit_transform(df_test_encoded['Profession'])

# Segmentation df_train
df_encoded.loc[df_encoded['Segmentation']=='A', 'Segmentation']= 0
df_encoded.loc[df_encoded['Segmentation']=='B', 'Segmentation']= 1
df_encoded.loc[df_encoded['Segmentation']=='C', 'Segmentation']= 2
df_encoded.loc[df_encoded['Segmentation']=='D', 'Segmentation']= 3
df_encoded['Segmentation']= df_encoded['Segmentation'].astype('int')

Segmentation = df_encoded.pop('Segmentation')
df_encoded['Segmentation'] = Segmentation
df_encoded.info()

df_test_encoded.info()

# Menambah fitur rasio
df_encoded['Age_Work_Experience_Ratio'] = df_encoded['Age'] / (df_encoded['Work_Experience'] + 1)  # +1 untuk menghindari pembagian dengan nol
df_encoded['Family_Size_Age_Ratio'] = df_encoded['Family_Size'] / (df_encoded['Age'] + 1)
df_test_encoded['Age_Work_Experience_Ratio'] = df_test_encoded['Age'] / (df_test_encoded['Work_Experience'] + 1)
df_test_encoded['Family_Size_Age_Ratio'] = df_test_encoded['Family_Size'] / (df_test_encoded['Age'] + 1)

# Menambah fitur interaksi
df_encoded['Age_Spending_Interaction'] = df_encoded['Age'] * df_encoded['Spending_Score']
df_test_encoded['Age_Spending_Interaction'] = df_test_encoded['Age'] * df_test_encoded['Spending_Score']

# MinMaxScaler
from sklearn.preprocessing import MinMaxScaler
scaler = MinMaxScaler()

cols_to_scale = ['Age', 'Work_Experience', 'Family_Size', 'Age_Work_Experience_Ratio', 'Family_Size_Age_Ratio', 'Age_Spending_Interaction', 'Spending_Score', 'Var_1']
df_encoded[cols_to_scale] = scaler.fit_transform(df_encoded[cols_to_scale])
df_test_encoded[cols_to_scale] = scaler.fit_transform(df_test_encoded[cols_to_scale])

df_encoded.head()

df_test_encoded.head()

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(df_encoded.drop(columns=['Segmentation']), df_encoded['Segmentation'], test_size=0.2, random_state=42)
print('X_train',X_train.shape)
print('y_train',y_train.shape)
print('X_test',X_test.shape)
print('y_test',y_test.shape)

from xgboost import plot_importance
from xgboost import XGBClassifier

# Inisialisasi Model
xgb_model = XGBClassifier(use_label_encoder=False, eval_metric='mlogloss', random_state=42)

xgb_model.fit(X_train, y_train)
plot_importance(xgb_model, max_num_features=10)
plt.show()

from sklearn.metrics import accuracy_score, classification_report
from sklearn.metrics import f1_score, precision_score, recall_score, roc_auc_score

y_pred = xgb_model.predict(X_test)

# Evaluasi performa
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, average='weighted')
recall = recall_score(y_test, y_pred, average='weighted')

print("Akurasi:", accuracy)
print("Precision:", precision)
print("Recall:", recall)
print(classification_report(y_test, y_pred))
print("AUC-ROC Score:", roc_auc_score(y_test, xgb_model.predict_proba(X_test), multi_class='ovr', average='weighted'))

from sklearn.model_selection import GridSearchCV

param_grid = {
    'n_estimators': [50, 100, 200],
    'max_depth': [3, 5, 10],
    'learning_rate': [0.01, 0.1, 0.2],
    'subsample': [0.8, 1.0]
}

grid_search = GridSearchCV(XGBClassifier(use_label_encoder=False, eval_metric='mlogloss'),
                           param_grid, cv=5, scoring='accuracy', n_jobs=-1)
grid_search.fit(X_train, y_train)
print("Best Parameters:", grid_search.best_params_)

# Inisialisasi Model
best_params = grid_search.best_params_
optimized_model = XGBClassifier(
    use_label_encoder=False,
    eval_metric='mlogloss',
    n_estimators=best_params['n_estimators'],
    max_depth=best_params['max_depth'],
    learning_rate=best_params['learning_rate'],
    subsample=best_params['subsample']
)

optimized_model.fit(X_train, y_train)
y_pred = optimized_model.predict(X_test)

# Evaluasi performa
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, average='weighted')
recall = recall_score(y_test, y_pred, average='weighted')

print("Akurasi:", accuracy)
print("Precision:", precision)
print("Recall:", recall)
print(classification_report(y_test, y_pred))
print("AUC-ROC Score:", roc_auc_score(y_test, optimized_model.predict_proba(X_test), multi_class='ovr', average='weighted'))

from sklearn.model_selection import StratifiedKFold

# Pisahkan Fitur dan Target
X = X_train
y = y_train

# Inisialisasi Model
optimized_model_xgb_kfold = optimized_model

# K-Fold Cross Validation
kf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

# Manual K-Fold
f1_scores, precision_scores, recall_scores = [], [], []

for train_index, test_index in kf.split(X, y):
    X_train, X_test = X.iloc[train_index], X.iloc[test_index]
    y_train, y_test = y.iloc[train_index], y.iloc[test_index]
    
    optimized_model_xgb_kfold.fit(X_train, y_train)
    y_pred = optimized_model_xgb_kfold.predict(X_test)
    
    f1_scores.append(f1_score(y_test, y_pred, average='weighted'))
    precision_scores.append(precision_score(y_test, y_pred, average='weighted'))
    recall_scores.append(recall_score(y_test, y_pred, average='weighted'))

print("Mean F1-Score:", np.mean(f1_scores))
print("Mean Precision:", np.mean(precision_scores))
print("Mean Recall:", np.mean(recall_scores))

from sklearn.linear_model import LogisticRegression

lr = LogisticRegression(random_state=42)
lr.fit(X_train, y_train)

# Prediksi
y_pred = lr.predict(X_test)

# Evaluasi performa
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, average='weighted')
recall = recall_score(y_test, y_pred, average='weighted')

print("Akurasi:", accuracy)
print("Precision:", precision)
print("Recall:", recall)
print(classification_report(y_test, y_pred))
print("AUC-ROC Score:", roc_auc_score(y_test, lr.predict_proba(X_test), multi_class='ovr', average='weighted'))

param_grid = {
    'C': [0.01, 0.1, 1, 10, 100],
    'penalty': ['l2'],
    'solver': ['lbfgs', 'saga'],
    'max_iter': [100, 200, 500],
    'multi_class': ['multinomial', 'ovr']
}

grid_search_lr = GridSearchCV(
    LogisticRegression(),
    param_grid,
    cv=5,
    scoring='accuracy',
    n_jobs=-1
)

grid_search_lr.fit(X_train, y_train)
print("Best Parameters:", grid_search_lr.best_params_)

# Inisialisasi Model
best_params = grid_search_lr.best_params_
optimized_model_lr = LogisticRegression(
    C=best_params['C'],
    penalty=best_params['penalty'],
    solver=best_params['solver'],
    max_iter=best_params['max_iter'],
    multi_class=best_params['multi_class']
)

optimized_model_lr.fit(X_train, y_train)
y_pred = optimized_model_lr.predict(X_test)

# Evaluasi performa
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, average='weighted')
recall = recall_score(y_test, y_pred, average='weighted')

print("Akurasi:", accuracy)
print("Precision:", precision)
print("Recall:", recall)
print(classification_report(y_test, y_pred))
print("AUC-ROC Score:", roc_auc_score(y_test, optimized_model_lr.predict_proba(X_test), multi_class='ovr', average='weighted'))

# Inisialisasi Model
optimized_model_lr_kfold = optimized_model_lr

# K-Fold Cross Validation
kf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

# Manual K-Fold
f1_scores, precision_scores, recall_scores = [], [], []

for train_index, test_index in kf.split(X, y):
    X_train, X_test = X.iloc[train_index], X.iloc[test_index]
    y_train, y_test = y.iloc[train_index], y.iloc[test_index]
    
    optimized_model_lr_kfold.fit(X_train, y_train)
    y_pred = optimized_model_lr_kfold.predict(X_test)
    
    f1_scores.append(f1_score(y_test, y_pred, average='weighted'))
    precision_scores.append(precision_score(y_test, y_pred, average='weighted'))
    recall_scores.append(recall_score(y_test, y_pred, average='weighted'))

print("Mean F1-Score:", np.mean(f1_scores))
print("Mean Precision:", np.mean(precision_scores))
print("Mean Recall:", np.mean(recall_scores))

y_pred_final = optimized_model.predict(df_test_encoded)
y_pred_final

label_mapping = {0: 'A', 1: 'B', 2: 'C', 3: 'D'}

# Ubah array numerik ke huruf
y_pred_segmentation = np.vectorize(label_mapping.get)(y_pred_final)
y_pred_segmentation

# DataFrame submission
submission = pd.DataFrame({
    'ID': df_test['ID'],
    'Segmentation': y_pred_segmentation
})
submission

submission['Segmentation'].value_counts()

submission.to_csv('submission.csv', index=False)

