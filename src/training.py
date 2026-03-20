from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from xgboost import XGBClassifier


def train_models(X, y):

    # Random Forest
    rf_model = RandomForestClassifier()
    rf_model.fit(X, y)

    # Decision Tree
    dt_model = DecisionTreeClassifier()
    dt_model.fit(X, y)

    # XGBoost
    xgb_model = XGBClassifier(use_label_encoder=False, eval_metric='logloss')
    xgb_model.fit(X, y)

    return rf_model, dt_model, xgb_model