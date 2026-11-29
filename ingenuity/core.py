"""Deterministic mock graph; no physical commands exist in this module."""
from __future__ import annotations

import json
import os
import time
from dataclasses import asdict, dataclass, replace
from pathlib import Path
from threading import Event, Lock
from typing import Callable, Literal
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field, model_validator

Color = Literal["blue", "yellow", "green"]
Slot = Literal["left", "middle", "right"]
Skill = Literal["place", "clear_slot", "acquire_hook", "engage_hook", "pull_hook",
                "return_hook", "pull_handle"]
SLOTS = ("left", "middle", "right")


class GoalDraft(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    left: Color
    middle: Color
    right: Color

    @model_validator(mode="after")
    def unique(self):
        if len(set(self.model_dump().values())) != 3:
            raise ValueError("Each fixture color must occur once")
        return self


@dataclass(frozen=True)
class Goal:
    goal_id: str
    draft: GoalDraft
    confirmed_at: float
    source: str


@dataclass(frozen=True)
class World:
    revision: int
    captured_at: float
    objects: tuple[tuple[str, str], ...]
    hook: bool = False
    handle: bool = False
    held: bool = False
    engaged: bool = False
    unknown: bool = False

    def locations(self) -> dict[str, str]:
        return dict(self.objects)


@dataclass(frozen=True)
class Proposal:
    goal_id: str
    revision: int
    skill: Skill
    object_id: str
    target: str


@dataclass(frozen=True)
class Verification:
    satisfied: tuple[str, ...]
    missing: tuple[str, ...]
    mismatch: tuple[str, ...]
    unknown: tuple[str, ...]

    @property
    def complete(self) -> bool:
        return len(self.satisfied) == 3 and not (self.missing or self.mismatch or self.unknown)


def verify(goal: Goal, world: World) -> Verification:
    if world.unknown or not 0 <= time.monotonic() - world.captured_at <= 10:
        return Verification((), (), (), SLOTS)
    satisfied, missing, mismatch, unknown = [], [], [], []
    for slot, wanted in goal.draft.model_dump().items():
        actual = [color for color, zone in world.objects if zone == slot]
        if len(actual) > 1:
            unknown.append(slot)
        elif not actual:
            missing.append(slot)
        elif actual[0] == wanted:
            satisfied.append(slot)
        else:
            mismatch.append(slot)
    return Verification(tuple(satisfied), tuple(missing), tuple(mismatch), tuple(unknown))


class MockRobot:
    """A fixture simulator. Observations are read from world, not model predictions."""
    def __init__(self, scenario: str = "bronze"):
        if scenario not in {"gold", "silver", "bronze", "no-tool"}:
            raise ValueError("Unknown fixture scenario")
        self.world = World(
            0, time.monotonic(),
            (("blue", "staging"), ("yellow", "staging" if scenario == "bronze" else "blocked"),
             ("green", "staging")),
            hook=scenario == "gold", handle=scenario == "silver",
        )
        self.fail_next = False

    def observe(self) -> World:
        return replace(self.world, captured_at=time.monotonic())

    def execute(self, p: Proposal) -> None:
        if self.fail_next:
            self.fail_next = False
            raise TimeoutError("Simulated uncertain execution")
        w = self.world
        loc = w.locations()
        updates = {}
        if p.skill in {"place", "clear_slot", "pull_handle"}:
            loc[p.object_id] = p.target
        elif p.skill == "acquire_hook":
            updates["held"] = True
        elif p.skill == "engage_hook":
            updates["engaged"] = True
        elif p.skill == "pull_hook":
            loc[p.object_id] = "staging"
            updates["engaged"] = False
        elif p.skill == "return_hook":
            updates["held"] = False
        self.world = replace(w, revision=w.revision + 1, objects=tuple(loc.items()), **updates)

    def disturb(self) -> None:
        loc = self.world.locations()
        loc["blue"] = "staging"
        self.world = replace(self.world, revision=self.world.revision + 1,
                             objects=tuple(loc.items()))


def candidates(goal: Goal, w: World, allow_hook: bool) -> list[Proposal]:
    if w.unknown or not 0 <= time.monotonic() - w.captured_at <= 10:
        return []
    loc = w.locations()
    if len(loc) != len(w.objects) or set(loc) != {"blue", "yellow", "green"}:
        return []
    if any(zone not in (*SLOTS, "staging", "blocked") for zone in loc.values()):
        return []
    if any(list(loc.values()).count(slot) > 1 for slot in SLOTS):
        return []

    def p(skill: Skill, obj: str, target: str) -> Proposal:
        return Proposal(goal.goal_id, w.revision, skill, obj, target)

    if w.held:
        blocked = [obj for obj, zone in loc.items() if zone == "blocked"]
        if not blocked:
            return [p("return_hook", "hook", "dock")] if not w.engaged else []
        if not allow_hook or not w.hook:
            return []
        return [p("pull_hook" if w.engaged else "engage_hook", blocked[0], "staging")]
    if w.engaged:
        return []
    for slot, wanted in goal.draft.model_dump().items():
        for obj, zone in loc.items():
            if zone == slot and obj != wanted:
                return [p("clear_slot", obj, "staging")]
    options = []
    for slot, wanted in goal.draft.model_dump().items():
        zone = loc.get(wanted)
        if zone == "staging":
            options.append(p("place", wanted, slot))
        elif zone == "blocked":
            if allow_hook and w.hook:
                options.append(p("acquire_hook", wanted, "dock"))
            if w.handle:
                options.append(p("pull_handle", wanted, "staging"))
    return options


def expected_effect(p: Proposal, before: World, after: World) -> bool:
    if after.unknown or after.revision != before.revision + 1:
        return False
    if p.skill == "acquire_hook":
        return after.held and not after.engaged
    if p.skill == "engage_hook":
        return after.held and after.engaged
    if p.skill == "pull_hook":
        return after.held and not after.engaged and after.locations().get(p.object_id) == "staging"
    if p.skill == "return_hook":
        return not after.held and not after.engaged
    return after.locations().get(p.object_id) == p.target


class Journal:
    def __init__(self, path: Path):
        self.path = path
        self.events: list[dict] = []

    def add(self, event: str, **details) -> None:
        row = {"event": event, "time": time.time(), "mode": "MOCK", **details}
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("a", encoding="utf-8") as file:
            file.write(json.dumps(row) + "\n")
            file.flush()
            os.fsync(file.fileno())
        self.events.append(row)


Chooser = Callable[[Goal, World, list[Proposal]], tuple[int, str]]


class Engine:
    def __init__(self, log_dir: Path, chooser: Chooser | None = None):
        self.lock = Lock()
        self.stopped = Event()
        self.chooser = chooser
        self.log_dir = log_dir
        self.robot = MockRobot()
        self.goal: Goal | None = None
        self.draft = GoalDraft(left="blue", middle="yellow", right="green")
        self.source = "manual"
        self.status = "IDLE"
        self.allow_hook = False
        self.steps = 0
        self.recoveries = 0
        self.last_model = "MOCK_POLICY"
        self.journal = Journal(log_dir / (uuid4().hex + ".jsonl"))

    def reset(self, scenario: str, allow_hook: bool = False) -> None:
        with self.lock:
            if self.status == "UNKNOWN_EXECUTION":
                raise ValueError("Uncertain execution: restart simulation only after inspection")
            self.robot = MockRobot(scenario)
            self.allow_hook = allow_hook
            self.stopped.clear()
            self.status = "IDLE"
            self.goal = None
            self.steps = self.recoveries = 0
            self.journal = Journal(self.log_dir / (uuid4().hex + ".jsonl"))
            self.journal.add("fixture_reset", scenario=scenario, hook_enabled=allow_hook)

    def teach(self, draft: GoalDraft, source: str = "manual") -> None:
        with self.lock:
            if self.goal is not None or self.stopped.is_set():
                raise ValueError("Reset the mock session before changing a confirmed goal")
            self.draft, self.source = draft, source
            self.status = "AWAITING_CONFIRMATION"

    def confirm(self) -> None:
        with self.lock:
            if self.goal or self.stopped.is_set():
                raise ValueError("Goal already confirmed or stop latched")
            self.goal = Goal(uuid4().hex, self.draft, time.time(), self.source)
            self.journal.add("goal_confirmed", goal_id=self.goal.goal_id,
                             requirements=self.draft.model_dump(), source=self.source)
            self.status = "OBSERVING"

    def stop(self) -> None:
        self.stopped.set()
        with self.lock:
            if self.status != "UNKNOWN_EXECUTION":
                self.status = "STOPPED"
            self.journal.add("dispatch_inhibited")

    def disturb(self) -> None:
        with self.lock:
            if self.status not in {"COMPLETE", "STOPPED"}:
                raise ValueError("Scene change only while parked or stopped")
            self.stopped.set()
            self.robot.disturb()
            self.status = "STOPPED"
            self.journal.add("mock_scene_changed", revision=self.robot.world.revision)

    def resume(self) -> None:
        with self.lock:
            if self.status != "STOPPED" or self.goal is None:
                raise ValueError("Cannot resume without stopped, known execution and goal")
            self.journal.add("mock_operator_reconciled", revision=self.robot.observe().revision)
            self.stopped.clear()
            self.status = "OBSERVING"

    def step(self) -> None:
        with self.lock:
            if self.stopped.is_set() or not self.goal:
                raise ValueError("Confirm goal and reconcile stop first")
            if self.status in {"UNKNOWN_EXECUTION", "UNRESOLVED"}:
                raise ValueError("Execution is unresolved")
            before = self.robot.observe()
            if verify(self.goal, before).complete and not before.held:
                self.status = "COMPLETE"
                return
            options = candidates(self.goal, before, self.allow_hook)
            if not options or self.steps >= 24:
                self.status = "UNRESOLVED"
                self.journal.add("unresolved", revision=before.revision)
                return
            self.status = "PLANNING"
            try:
                index, model = self.chooser(self.goal, before, options) if self.chooser else (
                    0, "MOCK_POLICY")
                if type(index) is not int or not 0 <= index < len(options):
                    raise ValueError("Invalid model candidate")
                proposal = options[index]
                self.last_model = model
                current = self.robot.observe()
                if self.stopped.is_set():
                    self.status = "STOPPED"
                    return
                if (current.revision != before.revision
                        or time.monotonic() - before.captured_at > 10
                        or proposal not in candidates(self.goal, current, self.allow_hook)):
                    raise ValueError("Stale or inadmissible proposal")
            except Exception as exc:
                self.status = "UNRESOLVED"
                self.journal.add("planning_rejected", error_type=type(exc).__name__)
                return
            action_id = uuid4().hex
            self.journal.add("intent", action_id=action_id, proposal=asdict(proposal), model=model)
            if self.stopped.is_set():
                self.status = "STOPPED"
                self.journal.add("not_sent", action_id=action_id)
                return
            self.status = "EXECUTING"
            self.steps += 1
            try:
                self.robot.execute(proposal)
                after = self.robot.observe()
            except Exception as exc:
                self.stopped.set()
                self.status = "UNKNOWN_EXECUTION"
                self.journal.add("unknown_execution", action_id=action_id,
                                 error_type=type(exc).__name__)
                return
            self.status = "VERIFYING"
            ok = expected_effect(proposal, before, after)
            self.journal.add("observed", action_id=action_id, verified=ok,
                             revision=after.revision, objects=after.locations(),
                             held=after.held, engaged=after.engaged)
            if not ok:
                self.recoveries += 1
                self.status = "OBSERVING" if self.recoveries <= 2 else "UNRESOLVED"
            elif verify(self.goal, after).complete and not after.held:
                self.status = "COMPLETE"
                self.journal.add("verified_complete", goal_id=self.goal.goal_id)
            else:
                self.status = "OBSERVING"

    def state(self) -> dict:
        with self.lock:
            w = self.robot.observe()
            result = verify(self.goal, w) if self.goal else None
            return {"mode": "MOCK — simulated fixture, no robot", "status": self.status,
                    "stopped": self.stopped.is_set(), "draft": self.draft.model_dump(),
                    "goal": self.goal.draft.model_dump() if self.goal else None,
                    "goal_id": self.goal.goal_id if self.goal else None,
                    "world": asdict(w), "verification": asdict(result) if result else None,
                    "model": self.last_model, "steps": self.steps,
                    "events": self.journal.events[-60:]}
