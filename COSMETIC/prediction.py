import pickle
import pandas as pd
import numpy as np

# Load the serialized assets securely from your notebook environment
with open("cosmetic_model.pkl", "rb") as f:
    assets = pickle.load(f)

tuned_model = assets["model"]
price_scaler = assets["scaler"]
expected_features = assets["features"]

def generate_anaura_recommendations(skin_type, category, selected_ingredients, brand, max_budget, dataset):
    """
    Executes structural rule filtering followed by algorithmic machine learning ranking
    to produce the top five customized product matches.
    """
    # 1. Base Demographic Filtering Rules
    filtered = dataset[(dataset[skin_type] == 1) & (dataset['Label'].str.lower() == category.lower())]
    filtered = filtered[filtered['Price'] <= max_budget]
    
    if brand != "Any Brand":
        filtered = filtered[filtered['Brand'] == brand]
        
    # 2. Ingredient Inclusion Matching Filters
    if selected_ingredients:
        # Evaluates structural inclusion across individual item records
        mask = filtered['Ingredients'].apply(
            lambda x: all(ing.lower() in str(x).lower() for ing in selected_ingredients) if pd.notnull(x) else False
        )
        filtered = filtered[mask]
        
    if filtered.empty:
        return None

    # 3. Scale & Model Feature Space Synchronization
    X_runtime = pd.DataFrame(index=filtered.index)
    X_runtime['Scaled_Price'] = price_scaler.transform(filtered[['Price']]).flatten()
    
    for s in ["Combination", "Dry", "Normal", "Oily", "Sensitive"]:
        X_runtime[s] = (filtered[s] == 1).astype(int).values
        
    X_runtime['Label'] = filtered['Label'].values
    X_runtime['Brand'] = filtered['Brand'].values
    
    # Generate runtime encoding patterns matching the training state
    X_encoded = pd.get_dummies(X_runtime, columns=['Label', 'Brand'], drop_first=True)
    X_encoded = X_encoded.reindex(columns=expected_features, fill_value=0)
    
    # 4. Probabilistic Extraction Optimization
    highest_class = max(tuned_model.classes_)
    highest_class_idx = list(tuned_model.classes_).index(highest_class)
    probabilities = tuned_model.predict_proba(X_encoded)[:, highest_class_idx]
    
    # 5. Compile Final Ranked Package
    output = filtered.copy()
    output['Prediction_Score'] = (probabilities * 100).round(1)
    
    return output.sort_values(by=['Prediction_Score', 'Rank'], ascending=False).head(5)