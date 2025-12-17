def test_basic_parking():
    ps = ParkingSystem(1, 1, 0)
    assert ps.addCar(1) is True    # big spot available
    assert ps.addCar(2) is True    # medium spot available
    assert ps.addCar(3) is False   # no small spots


def test_overflow_same_type():
    ps = ParkingSystem(1, 0, 0)
    assert ps.addCar(1) is True    # uses the only big spot
    assert ps.addCar(1) is False   # no big spots left


def test_mixed_order_usage():
    ps = ParkingSystem(2, 1, 1)
    assert ps.addCar(1) is True    # big → 1 left
    assert ps.addCar(3) is True    # small → 0 left
    assert ps.addCar(1) is True    # big → 0 left
    assert ps.addCar(1) is False   # no big spots left
