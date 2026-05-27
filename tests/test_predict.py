def test_predict_returns_mock_response(client):
    response = client.post(
        "/api/v1/predict",
        json={"url": "https://example.com/login"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["original_url"] == "https://example.com/login"
    assert data["normalized_url"]
    assert data["model_name"] == "xgboost"
    assert data["prediction"] in ("phishing", "benign")
    assert 0.0 <= data["risk_score"] <= 1.0
    assert 0.0 <= data["confidence"] <= 1.0
    assert isinstance(data["features_summary"], dict)
    assert data["defense_applied"] is False
    assert "version" in data


def test_predict_with_defense_and_custom_model(client):
    response = client.post(
        "/api/v1/predict",
        json={
            "url": "example.com/path",
            "model_name": "random_forest",
            "apply_defense": True,
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data["model_name"] == "random_forest"
    assert data["defense_applied"] is True
    assert data["normalized_url"].startswith("https://")


def test_predict_rejects_invalid_url(client):
    response = client.post(
        "/api/v1/predict",
        json={"url": "   "},
    )
    assert response.status_code == 422
