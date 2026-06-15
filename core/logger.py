import pandas as pd
import os

FILE = "data/vehicle_logs.csv"

def save_log(record):

    df = pd.DataFrame([record])

    if not os.path.exists(FILE):

        df.to_csv(
            FILE,
            index=False
        )

    else:

        df.to_csv(
            FILE,
            mode="a",
            header=False,
            index=False
        )