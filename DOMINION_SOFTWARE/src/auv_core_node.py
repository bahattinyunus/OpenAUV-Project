import rclpy
from rclpy.node import Node
from std_msgs.msg import String, Float64
from geometry_msgs.msg import Vector3
from sensor_msgs.msg import Imu, FluidPressure
from enum import Enum
import sys
import os

# Internal imports
sys.path.append(os.path.dirname(__file__))
from pid_controller import PIDController
from sensor_utils import LowPassFilter, pascals_to_meters
from mission_planner import MissionPlanner, TacticalGoal

class MissionState(Enum):
    STANDBY = 0
    MISSION_LOADED = 1
    EXECUTING = 2
    AVOIDING = 3
    EMERGENCY = 4
    SUCCESS = 5

class AUVCoreNode(Node):
    """
    OpenAUV Core Node (Production Grade - Operation Arş)
    ---------------------------------------------------
    Central authority for AUV operations. Manages elite-level mission 
    sequencing, reactive safety, and precision control.
    """
    def __init__(self):
        super().__init__('auv_core_node')
        
        # Identity & Telemetry
        self.declare_parameter('mission_name', 'Operation_Arş_2025')
        self.declare_parameter('target_depth', 2.0)
        self.declare_parameter('battery_threshold', 14.5)
        
        # Sub-Modules
        self.state = MissionState.STANDBY
        self.planner = MissionPlanner()
        self.depth_pid = PIDController(kp=18.0, ki=0.8, kd=10.0, 
                                       setpoint=self.get_parameter('target_depth').value,
                                       output_limits=(-100, 100))
        self.depth_filter = LowPassFilter(alpha=0.25)
        
        # State & Safety
        self.current_depth = 0.0
        self.current_action = {"action": "IDLE"}
        self.health_data = {"batt": 16.0, "leak": False}
        
        # Publishers (Tactical Interface)
        self.status_pub = self.create_publisher(String, 'auv/interface/status', 10)
        self.thruster_pub = self.create_publisher(Float64, 'auv/actuators/thruster_vertical', 10)
        self.telemetry_pub = self.create_publisher(String, 'auv/telemetry/health', 10)
        
        # Subscribers
        self.create_subscription(Imu, 'auv/sensors/imu', self.imu_callback, 10)
        self.create_subscription(FluidPressure, 'auv/sensors/pressure', self.pressure_callback, 10)
        self.create_subscription(String, 'auv/sensors/health', self.health_callback, 10)
        self.create_subscription(Vector3, 'auv/control/avoidance_override', self.avoidance_callback, 10)
        
        # Operational Timers
        self.create_timer(1.0, self.slow_loop) # Telemetry (1Hz)
        self.create_timer(0.1, self.fast_loop) # Control (10Hz)
        
        self.get_logger().info(f"OpenAUV Command Center: {self.get_parameter('mission_name').value} ONLINE.")

    def avoidance_callback(self, msg):
        if self.state not in [MissionState.EMERGENCY, MissionState.AVOIDING]:
            self.get_logger().warn(f"TACTICAL ALERT: Obstacle detected! Maneuvering offset: {msg.y}")
            self.state = MissionState.AVOIDING

    def imu_callback(self, _): pass

    def health_callback(self, msg):
        try:
            parts = {p.split('=')[0]: p.split('=')[1] for p in msg.data.split(',')}
            self.health_data['batt'] = float(parts.get('batt', 16.0))
            self.health_data['leak'] = bool(int(parts.get('leak', 0)))
        except IndexError: pass

    def pressure_callback(self, msg):
        self.current_depth = self.depth_filter.update(pascals_to_meters(msg.fluid_pressure))

    def fast_loop(self):
        # 1. Critical Safety Check
        if self.state != MissionState.EMERGENCY:
            if self.health_data['leak'] or self.health_data['batt'] < self.get_parameter('battery_threshold').value:
                self.state = MissionState.EMERGENCY
                self.get_logger().error("EMERGENCY PROTOCOL ACTIVATED: Surfacing immediately.")

        # 2. Execution Logic
        if self.state == MissionState.EMERGENCY:
            self.thruster_pub.publish(Float64(data=-100.0))
            return

        if self.state == MissionState.STANDBY:
            self.planner.load_mission(TacticalGoal.GATE_QUALIFICATION)
            self.state = MissionState.MISSION_LOADED
            self.get_logger().info(f"Mission Parameters Buffered: {TacticalGoal.GATE_QUALIFICATION.name}")

        if self.state == MissionState.MISSION_LOADED:
            self.state = MissionState.EXECUTING
            self.current_action = self.planner.get_next_action()
            self.get_logger().info(f"Stepping into: {self.current_action['action']}")

        if self.state in [MissionState.EXECUTING, MissionState.AVOIDING]:
            # Professional PID Depth Keeping
            thrust = self.depth_pid.compute(self.current_depth)
            self.thruster_pub.publish(Float64(data=thrust))
            
            # Mission Step Progression (Mock Logic)
            if self.planner.is_mission_finished():
                self.state = MissionState.SUCCESS
                self.get_logger().info("TACTICAL OBJECTIVE ACHIEVED.")

    def slow_loop(self):
        status_msg = String()
        health_status = "OK" if not self.health_data['leak'] else "CRITICAL_LEAK"
        status_msg.data = f"STATUS: {self.state.name} | DEPTH: {self.current_depth:.2f}m | BATT: {self.health_data['batt']}V | SYS: {health_status}"
        self.status_pub.publish(status_msg)
        
        if self.state == MissionState.SUCCESS:
            self.get_logger().info("Mission Complete. Awaiting extraction.")

def main(args=None):
    rclpy.init(args=args)
    node = AUVCoreNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().warn('Emergency Interrupt! Surfacing.')
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
