from modules.weather_service import get_supported_districts


def test_supported_districts_include_major_locations():
    districts = get_supported_districts()

    assert "Hyderabad" in districts
    assert "Warangal" in districts
    assert len(districts) > 10
