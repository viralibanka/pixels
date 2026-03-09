from sklearn.ensemble import RandomForestClassifier, DecisionTreeClassifier
from xgboost import XGBClassifier
import joblib

def train_models(X_train, y_train):
    """Trains multiple models and selects the best one."""
    
    # 1. Define Models
    models = {
        'Decision Tree': DecisionTreeClassifier(random_state=42),
        'Random Forest': RandomForestClassifier(random_state=42, class_weight='balanced'),
        'XGBoost': XGBClassifier(random_state=42, scale_pos_weight=(y_train == 0).sum() / (y_train == 1).sum())
    }
    
    trained_models = {}
    
    print("Training models...")
    for name, model in models.items():
        model.fit(X_train, y_train)
        trained_models[name] = model
        print(f"{name} trained successfully.")
        
    return trained_models

def save_best_model(models, X_test, y_test):
    """Evaluates and saves the best performing model."""
    from sklearn.metrics import f1_score
    
    best_model_name = None
    best_f1 = 0
    
    for name, model in models.items():
        y_pred = model.predict(X_test)
        f1 = f1_score(y_test, y_pred)
        print(f"{name} F1 Score: {f1:.4f}")
        
        if f1 > best_f1:
            best_f1 = f1
            best_model_name = name
            
    # Save the best model
    joblib.dump(models[best_model_name], 'models/best_model.pkl')
    print(f"Best Model ({best_model_name}) saved to models/best_model.pkl")
    return best_model_name