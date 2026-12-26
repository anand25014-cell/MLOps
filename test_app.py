from app import predict_price

def test_predict_price():
    assert predict_price(1000) == 2000000

def test_zero_area():
    assert predict_price(0) == 0