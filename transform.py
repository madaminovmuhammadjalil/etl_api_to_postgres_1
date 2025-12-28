def transform_data(df):
    df = df.drop_duplicates()
    df = df[["id", "title", "price", "category"]]
    df["price"] = df["price"].astype(float)
    return df
