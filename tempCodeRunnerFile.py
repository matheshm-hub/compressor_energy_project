import pandas as pd

data = pd.read_csv("compressor_data.csv")

print("Compressor Energy Analysis\n")

for index,row in data.iterrows():

    load = row["Load_Percentage"]
    pressure = row["Air_Pressure_bar"]
    temperature = row["Temperature_C"]

    if load < 30:
        print("Idle Compressor Detected -> Turn OFF")

    if pressure > 7.2:
        print("High Pressure -> Reduce Pressure")

    if temperature > 45:
        print("High Temperature -> Maintenance Required")