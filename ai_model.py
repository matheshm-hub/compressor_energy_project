import pandas as pd
from sklearn.linear_model import LinearRegression

data = pd.read_csv("compressor_data.csv")

X = data[["Air_Pressure_bar","Temperature_C","Load_Percentage"]]
y = data["Power_kw"]

model = LinearRegression()
model.fit(X,y)

# create input with column names
new_data = pd.DataFrame([[7.1,40,80]],
columns=["Air_Pressure_bar","Temperature_C","Load_Percentage"])

prediction = model.predict(new_data)

print("Predicted Power Consumption:", prediction)