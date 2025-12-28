from sqlalchemy import create_engine

def load_data(df):
    engine = create_engine("postgresql://postgres:postgres@localhost:5432/etl_db")

    with engine.connect() as conn:
        print("CONNECTED ✅")

    df.to_sql("products", engine, if_exists="replace", index=False)

