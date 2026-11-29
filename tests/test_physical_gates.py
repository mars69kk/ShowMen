import hashlib
import time

import pytest

from ingenuity import physical


def test_camera_freshness():
    stamp = time.time_ns()
    assert physical.check_fresh(stamp, 5) == stamp
    for bad in (None, stamp - 10_000_000_000, stamp + 10_000_000_000):
        with pytest.raises(ValueError):
            physical.check_fresh(bad, 5)
    with pytest.raises(ValueError):
        physical.check_fresh(stamp, 5, newer_than=stamp)


def test_approved_file_only(tmp_path, monkeypatch):
    local = tmp_path / "local-calibration"
    local.mkdir()
    monkeypatch.setattr(physical, "ROOT", local)
    source = local / "skill.json"
    source.write_text("{}")
    entry = physical.ReviewedSequence(
        sequence_id="direct", description="locally reviewed direct task",
        source=str(source), sha256=hashlib.sha256(b"{}").hexdigest())
    assert physical.reviewed_source(entry) == "{}"
    source.write_text("changed")
    with pytest.raises(ValueError):
        physical.reviewed_source(entry)
    with pytest.raises(ValueError):
        physical.local_file(tmp_path / "outside.json")


def test_pose_or_revision_change_rejected():
    assert physical.unchanged(("arm", 1, (0.0,)), ("arm", 1, (0.005,)))
    assert not physical.unchanged(("arm", 1, (0.0,)), ("arm", 2, (0.0,)))
    assert not physical.unchanged(("arm", 1, (0.0,)), ("arm", 1, (0.1,)))
