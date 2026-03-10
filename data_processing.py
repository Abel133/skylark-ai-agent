import pandas as pd

def normalize_data(items):

    records = []

    for item in items:

        row = {"name": item.get("name")}

        for col in item.get("column_values", []):

            title = col.get("column", {}).get("title")
            text = col.get("text")

            if title:
                row[title] = text

        records.append(row)

    df = pd.DataFrame(records)

    df.fillna("Unknown", inplace=True)

    return df