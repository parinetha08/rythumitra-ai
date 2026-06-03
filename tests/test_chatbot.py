from modules.weather_service import build_farming_advisory


def test_farming_advisory_warns_about_likely_rain():
    advisory = build_farming_advisory(
        current={
            "wind_speed": 10,
            "temperature": 28,
            "humidity": 70,
            "condition": "Cloudy",
        },
        forecast=[
            {
                "rain_probability": 80,
                "rainfall_mm": 12,
            }
        ],
    )

    assert any("Postpone irrigation" in item for item in advisory)
