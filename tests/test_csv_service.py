from services.csv_service import read_csv


def test_read_csv():
    df = read_csv("input/customers.csv")

    assert len(df) > 0
    assert "user_id" in df.columns