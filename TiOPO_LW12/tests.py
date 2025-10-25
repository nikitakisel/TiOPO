import pytest
from variant13 import Area


@pytest.fixture
def area_instance():
    return Area(5)


class TestArea:
    def test_point_in_first_area(self, area_instance):
        assert area_instance.isPointInArea(0, 0)
        assert area_instance.isPointInArea(2, 2)

        assert area_instance.isPointInArea(0, 4.9999)
        assert area_instance.isPointInArea(0, 5)
        assert not area_instance.isPointInArea(0, 5.0001)

        assert area_instance.isPointInArea(4.9999, 0)
        assert area_instance.isPointInArea(5, 0)
        assert not area_instance.isPointInArea(5.0001, 0)

        assert area_instance.isPointInArea(2.9999, 3.9999)
        assert area_instance.isPointInArea(3, 4)
        assert not area_instance.isPointInArea(3.0001, 4.0001)

    def test_point_in_second_area(self, area_instance):
        assert area_instance.isPointInArea(0, 0)
        assert area_instance.isPointInArea(-2, -2)

        assert area_instance.isPointInArea(-2.4999, -2.4999)
        assert area_instance.isPointInArea(-2.5, -2.5)
        assert not area_instance.isPointInArea(-2.5001, -2.5001)

        assert area_instance.isPointInArea(0, -4.9999)
        assert area_instance.isPointInArea(0, -5)
        assert not area_instance.isPointInArea(0, -5.0001)

        assert area_instance.isPointInArea(-4.9999, 0)
        assert area_instance.isPointInArea(-5, 0)
        assert not area_instance.isPointInArea(-5.0001, 0)

    def test_point_not_in_area(self, area_instance):
        assert not area_instance.isPointInArea(5, 5)
        assert not area_instance.isPointInArea(-2, 2)
        assert not area_instance.isPointInArea(-5, -5)
        assert not area_instance.isPointInArea(2, -2)
