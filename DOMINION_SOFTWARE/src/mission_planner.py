#!/usr/bin/env python3
from enum import Enum

class TacticalGoal(Enum):
    IDLE = 0
    GATE_QUALIFICATION = 1
    BUOY_DETECTION = 2
    PIPELINE_INSPECTION = 3
    RECOVERY_DOCKING = 4

class MissionPlanner:
    """
    OpenAUV Strategic Mission Sequencer
    -----------------------------------
    Translates tactical goals into a sequence of operational steps.
    Used by the core node to manage high-level mission flow.
    """
    def __init__(self):
        self.current_mission = TacticalGoal.IDLE
        self.step_index = 0
        self.mission_queue = []

    def load_mission(self, goal: TacticalGoal):
        self.current_mission = goal
        self.step_index = 0
        
        if goal == TacticalGoal.GATE_QUALIFICATION:
            self.mission_queue = [
                {"action": "SEARCH", "target": "orange_gate", "timeout": 60},
                {"action": "ALIGN", "target": "orange_gate", "tolerance": 0.05},
                {"action": "THRUST", "duration": 10.0, "power": 0.6},
                {"action": "SURFACE", "timeout": 30}
            ]
        elif goal == TacticalGoal.PIPELINE_INSPECTION:
            self.mission_queue = [
                {"action": "DIVE", "depth": 3.0},
                {"action": "FOLLOW", "target": "pipe_segment", "duration": 120},
                {"action": "DETECT", "target": "leak_visual", "not_critical": True},
                {"action": "SURFACE"}
            ]
        else:
            self.mission_queue = [{"action": "HOVER", "duration": 5.0}]

    def get_next_action(self):
        if self.step_index < len(self.mission_queue):
            action = self.mission_queue[self.step_index]
            self.step_index += 1
            return action
        return {"action": "COMPLETE"}

    def is_mission_finished(self):
        return self.step_index >= len(self.mission_queue)

    def get_mission_status(self):
        if self.current_mission == TacticalGoal.IDLE:
            return "Mission: INACTIVE"
        return f"Executing {self.current_mission.name} - Step {self.step_index}/{len(self.mission_queue)}"
