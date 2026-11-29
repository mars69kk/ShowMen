import pytest
from PIL import Image, ImageDraw

from ingenuity.core import GoalDraft
from ingenuity.vision import Calibration, classify, compare


def test_independent_color_fixture():
    calibration = Calibration(width=300, height=100, left=(0, 0, 100, 100),
                              middle=(100, 0, 200, 100), right=(200, 0, 300, 100))
    image = Image.new("RGB", (300, 100))
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, 99, 99), fill=(0, 90, 255))
    draw.rectangle((100, 0, 199, 99), fill=(255, 220, 0))
    draw.rectangle((200, 0, 299, 99), fill=(0, 190, 40))
    goal = GoalDraft(left="blue", middle="yellow", right="green")
    assert compare(goal, classify(image, calibration))["image_matches_goal"]
    draw.rectangle((100, 0, 199, 99), fill=(150, 150, 150))
    result = compare(goal, classify(image, calibration))
    assert not result["image_matches_goal"]
    assert result["unknown"] == ["middle"]
    assert result["physical_completion"].startswith("NOT_ESTABLISHED")
    with pytest.raises(ValueError):
        classify(Image.new("RGB", (10, 10)), calibration)


def test_calibration_requires_nonoverlap():
    with pytest.raises(ValueError):
        Calibration(width=300, height=100, left=(0, 0, 101, 100),
                    middle=(100, 0, 200, 100), right=(200, 0, 300, 100))
