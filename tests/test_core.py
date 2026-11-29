from dataclasses import replace
import time

import pytest
from fastapi.testclient import TestClient

from ingenuity.app import create_app
from ingenuity.core import Engine, GoalDraft, candidates, verify


def run(e):
    for _ in range(25):
        e.step()
        if e.status in {"COMPLETE", "UNRESOLVED", "UNKNOWN_EXECUTION", "STOPPED"}:
            return
    pytest.fail("Graph did not terminate")


@pytest.mark.parametrize("scenario,hook,skill", [
    ("bronze", False, "place"), ("silver", False, "pull_handle"),
    ("gold", True, "pull_hook")])
def test_paths(tmp_path, scenario, hook, skill):
    e = Engine(tmp_path)
    e.reset(scenario, hook)
    e.confirm()
    run(e)
    assert e.status == "COMPLETE"
    assert verify(e.goal, e.robot.observe()).complete
    assert skill in [x["proposal"]["skill"] for x in e.journal.events if x["event"] == "intent"]
    assert not e.robot.world.held
    assert e.journal.path.exists()


def test_gate_and_missing_tool(tmp_path):
    for scenario in ("gold", "no-tool"):
        e = Engine(tmp_path)
        e.reset(scenario)
        e.confirm()
        run(e)
        assert e.status == "UNRESOLVED"
        assert not verify(e.goal, e.robot.observe()).complete


def test_rework_goal_preserved(tmp_path):
    e = Engine(tmp_path)
    e.confirm()
    run(e)
    goal = e.goal
    e.disturb()
    assert not verify(goal, e.robot.observe()).complete
    with pytest.raises(ValueError):
        e.step()
    e.resume()
    run(e)
    assert e.goal == goal
    assert e.status == "COMPLETE"


def test_unknown_never_replayed(tmp_path):
    e = Engine(tmp_path)
    e.confirm()
    e.robot.fail_next = True
    e.step()
    assert e.status == "UNKNOWN_EXECUTION"
    for call in (e.resume, e.step):
        with pytest.raises(ValueError):
            call()
    e.stop()
    assert e.status == "UNKNOWN_EXECUTION"
    assert e.steps == 1


def test_stale_and_unknown(tmp_path):
    e = Engine(tmp_path)
    e.confirm()
    w = replace(e.robot.observe(), captured_at=time.monotonic()-20)
    assert not candidates(e.goal, w, False)
    assert len(verify(e.goal, w).unknown) == 3
    assert not verify(e.goal, replace(w, unknown=True)).complete


def test_invalid_model(tmp_path):
    e = Engine(tmp_path, lambda *_: (999, "bad-model"))
    e.confirm()
    e.step()
    assert e.status == "UNRESOLVED"
    assert e.steps == 0


def test_goal_is_immutable(tmp_path):
    e = Engine(tmp_path)
    e.confirm()
    with pytest.raises(ValueError):
        e.teach(GoalDraft(left="green", middle="yellow", right="blue"))
    with pytest.raises(ValueError):
        GoalDraft(left="blue", middle="blue", right="green")


def test_api(tmp_path):
    c = TestClient(create_app(tmp_path))
    h = {"X-Ingenuity": "local"}
    assert c.get("/").status_code == 200
    assert c.post("/api/confirm", json={}).status_code == 403
    assert c.post("/api/confirm", headers=h, json={}).status_code == 200
    for _ in range(3):
        response = c.post("/api/step", headers=h, json={})
        assert response.status_code == 200
    assert response.json()["status"] == "COMPLETE"
    assert c.post("/api/stop", headers=h, json={}).json()["stopped"]
    assert c.post("/api/step", headers=h, json={}).status_code == 409


def test_physical_mode_denied(monkeypatch, tmp_path):
    monkeypatch.setenv("INGENUITY_MODE", "physical")
    with pytest.raises(RuntimeError):
        create_app(tmp_path)
