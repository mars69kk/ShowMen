"""Independent, offline calibrated ROI color classifier; not motion authority."""
import argparse
import colorsys
import json
from collections import Counter
from pathlib import Path

from pydantic import BaseModel, ConfigDict, Field, model_validator

from .core import GoalDraft


class Calibration(BaseModel):
    model_config = ConfigDict(extra="forbid")
    width: int = Field(gt=0)
    height: int = Field(gt=0)
    left: tuple[int, int, int, int]
    middle: tuple[int, int, int, int]
    right: tuple[int, int, int, int]
    minimum_fraction: float = Field(default=0.55, ge=0.5, le=1)

    @model_validator(mode="after")
    def bounds(self):
        regions = [self.left, self.middle, self.right]
        for x0, y0, x1, y1 in regions:
            if not (0 <= x0 < x1 <= self.width and 0 <= y0 < y1 <= self.height):
                raise ValueError("ROI outside calibrated frame")
        for i, a in enumerate(regions):
            for b in regions[i+1:]:
                if max(a[0], b[0]) < min(a[2], b[2]) and max(a[1], b[1]) < min(a[3], b[3]):
                    raise ValueError("Overlapping slot ROIs")
        return self


def pixel_color(rgb: tuple[int, int, int]) -> str:
    h, s, v = colorsys.rgb_to_hsv(*(channel / 255 for channel in rgb))
    if s < 0.40 or v < 0.25:
        return "unknown"
    if 0.10 <= h <= 0.19:
        return "yellow"
    if 0.22 <= h <= 0.45:
        return "green"
    if 0.53 <= h <= 0.71:
        return "blue"
    return "unknown"


def classify(image, calibration: Calibration) -> dict:
    if image.size != (calibration.width, calibration.height):
        raise ValueError("Frame resolution differs from calibration")
    image = image.convert("RGB")
    result = {}
    for slot in ("left", "middle", "right"):
        roi = image.crop(getattr(calibration, slot))
        roi.thumbnail((100, 100))
        counts = Counter(pixel_color(pixel) for pixel in roi.getdata())
        label, count = counts.most_common(1)[0]
        fraction = count / sum(counts.values())
        result[slot] = {"color": label if fraction >= calibration.minimum_fraction else "unknown",
                        "fraction": round(fraction, 3)}
    return result


def compare(goal: GoalDraft, observed: dict) -> dict:
    slots = goal.model_dump()
    unknown = [s for s in slots if observed[s]["color"] == "unknown"]
    mismatch = [s for s, c in slots.items() if s not in unknown and observed[s]["color"] != c]
    return {"image_matches_goal": not unknown and not mismatch,
            "unknown": unknown, "mismatch": mismatch,
            "physical_completion": "NOT_ESTABLISHED: offline frame has no freshness proof"}


def main():
    from PIL import Image

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    parser.add_argument("calibration", type=Path)
    parser.add_argument("goal", type=Path)
    args = parser.parse_args()
    calibration = Calibration.model_validate_json(args.calibration.read_text())
    goal = GoalDraft.model_validate_json(args.goal.read_text())
    with Image.open(args.image) as image:
        observed = classify(image, calibration)
    print(json.dumps({"observed": observed, **compare(goal, observed)}, indent=2))


if __name__ == "__main__":
    main()
