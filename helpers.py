import mlflow
import hashlib
import pandas as pd
from sklearn.metrics import r2_score, root_mean_squared_error, mean_absolute_error, accuracy_score, f1_score, precision_score

def log_data_info(df: pd.DataFrame, name: str):
    """Log data characteristics to track changes"""
    mlflow.log_param(f"{name}_shape", df.shape)
    mlflow.log_param(f"{name}_columns", list(df.columns))
    
    # Hash of data content (detect any change)
    data_hash = hashlib.md5(df.to_json().encode()).hexdigest()[:8]
    mlflow.log_param(f"{name}_version", data_hash)


def evaluate_regression(model, X_test:pd.DataFrame, y_test:pd.Series):
    y_pred = model.predict(X_test)
    rmse = root_mean_squared_error(y_test, y_pred)
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    print(rmse, mae, r2)
    # log metrics
    mlflow.log_metric("rmse", rmse)
    mlflow.log_metric("mae", mae)
    mlflow.log_metric("r2", r2)
    return y_pred


def check_metrics(run_names:list[str]):
    runs = mlflow.search_runs()
    print(runs.loc[runs["tags.mlflow.runName"].isin(run_names), ["tags.mlflow.runName","metrics.rmse","metrics.mae","metrics.r2"]])
