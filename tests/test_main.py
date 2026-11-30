from src.main import structural_similarity, feature_matcher, validate_overlay, demo

def test_structural_similarity():
    image1 = [1, 2, 3, 4, 5]
    image2 = [1, 2, 3, 4, 5]
    assert structural_similarity(image1, image2) == 0.0

def test_feature_matcher():
    image1 = [1, 2, 3, 4, 5]
    image2 = [1, 2, 3, 4, 5]
    assert feature_matcher(image1, image2) == 5

def test_validate_overlay():
    overlay1 = "speedometer"
    overlay2 = "speedometer"
    assert validate_overlay(overlay1, overlay2) == True

def test_demo_output():
    result = demo()
    assert result == {
        "feature_matcher": 5,
        "overlay_validation": True,
        "structural_similarity": 0.0
    }
