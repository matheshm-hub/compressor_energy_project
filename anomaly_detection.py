import pandas as pd
from sklearn.ensemble import IsolationForest

data = pd.read_csv("compressor_data.csv")

features = data[["Air_Pressure_bar","Temperature_C","Power_kw"]]

model = IsolationForest(contamination=0.05)

data["Anomaly"] = model.fit_predict(features)

print(data[data["Anomaly"] == -1])