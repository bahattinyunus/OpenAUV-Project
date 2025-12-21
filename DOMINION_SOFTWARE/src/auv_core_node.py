import rclpy
from rclpy.node import Node
from std_msgs.msg import String, Float64
from geometry_msgs.msg import Vector3
from sensor_msgs.msg import Imu, FluidPressure
from enum import Enum
import sys
import os

# Internal import for PID and Utils
sys.path.append(os.path.dirname(__file__))
from pid_controller import PIDController
from sensor_utils import LowPassFilter, pascals_to_meters

class MissionState(Enum):
    STANDBY = 0
    DIVING = 1
    MISSION = 2
    SURFACING = 3
    EMERGENCY = 4
    AVOIDING = 5

class AUVCoreNode(Node):
    """
    OpenAUV Core Node
    -----------------
    Manages mission states, depth control via PID, and system health.
    Includes Phase 4: Dynamic Obstacle Avoidance integration.
    """
    def __init__(self):
        super().__init__('auv_core_node')
        
        # Parameters
        self.declare_parameter('mission_name', 'Deep_Search_2025')
        self.declare_parameter('target_depth', 2.0)
        self.declare_parameter('battery_threshold', 14.5) # Voltage
        
        # State Management
        self.state = MissionState.STANDBY
        self.prev_state = MissionState.STANDBY
        
        # PID Controller for Depth
        self.depth_pid = PIDController(kp=15.0, ki=0.5, kd=8.0, 
                                       setpoint=self.get_parameter('target_depth').value,
                                       output_limits=(-100, 100))
        
        # Sensor Filtering
        self.depth_filter = LowPassFilter(alpha=0.3) # 0.3 for smooth depth
        
        # Control Offsets
        self.avoidance_offset_yaw = 0.0
        self.avoidance_active_timer = 0
        
        # Publishers
        self.status_pub = self.create_publisher(String, 'auv/status', 10)
        self.thruster_pub = self.create_publisher(Float64, 'auv/thruster_cmd', 10)
        
        # Subscribers
        self.imu_sub = self.create_subscription(Imu, 'auv/imu', self.imu_callback, 10)
        self.pressure_sub = self.create_subscription(FluidPressure, 'auv/pressure', self.pressure_callback, 10)
        # Mocking battery/leak via string for demo
        self.health_sub = self.create_subscription(String, 'auv/health_mock', self.health_callback, 10)
        self.avoidance_sub = self.create_subscription(Vector3, 'auv/control/avoidance_offset', self.avoidance_callback, 10)
        
        # Timers
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.control_timer = self.create_timer(0.1, self.control_loop)
        
        self.current_depth = 0.0
        self.battery_voltage = 16.0
        self.leak_detected = False
        
        self.get_logger().info('OpenAUV Core Node 4.0 initialized. Autonomous features active.')

    def avoidance_callback(self, msg):
        self.avoidance_offset_yaw = msg.y
        self.avoidance_active_timer = 10 # Stay in avoidance for ~1 second after last msg
        
        if self.state != MissionState.EMERGENCY and self.state != MissionState.AVOIDING:
            self.prev_state = self.state
            self.state = MissionState.AVOIDING
            self.get_logger().warn("Obstacle Avoidance active! Overriding mission path.")

    def imu_callback(self, msg):
        pass

    def health_callback(self, msg):
        # Format: "batt=14.2,leak=0"
        try:
            parts = msg.data.split(',')
            self.battery_voltage = float(parts[0].split('=')[1])
            self.leak_detected = bool(int(parts[1].split('=')[1]))
        except:
            pass

    def pressure_callback(self, msg):
        raw_depth = pascals_to_meters(msg.fluid_pressure)
        self.current_depth = self.depth_filter.update(raw_depth)

    def check_fail_safes(self):
        if self.leak_detected:
            self.get_logger().error("CRITICAL: LEAK DETECTED! Initiating emergency protocol.")
            return True
        if self.battery_voltage < self.get_parameter('battery_threshold').value:
            self.get_logger().warn(f"LOW BATTERY: {self.battery_voltage}V. Surfacing.")
            return True
        return False

    def control_loop(self):
        # Fail-Safe check
        if self.state != MissionState.EMERGENCY and self.check_fail_safes():
            self.state = MissionState.EMERGENCY

        if self.avoidance_active_timer > 0:
            self.avoidance_active_timer -= 1
            if self.avoidance_active_timer == 0 and self.state == MissionState.AVOIDING:
                self.state = self.prev_state
                self.get_logger().info("Obstacle cleared. Resuming mission.")

        if self.state == MissionState.EMERGENCY:
            # Full power to vertical thrusters for surfacing (Negative output often means up in AUVs)
            msg = Float64()
            msg.data = -100.0 
            self.thruster_pub.publish(msg)
            return

        if self.state == MissionState.DIVING or self.state == MissionState.MISSION or self.state == MissionState.AVOIDING:
            # Depth PID still runs during avoidance to maintain altitude
            thruster_output = self.depth_pid.compute(self.current_depth)
            
            msg = Float64()
            msg.data = thruster_output
            self.thruster_pub.publish(msg)
            
            if self.state == MissionState.AVOIDING:
                # In a real AUV, we would also publish yaw commands here
                pass
            
            if self.state == MissionState.DIVING and abs(self.current_depth - self.depth_pid.setpoint) < 0.1:
                self.state = MissionState.MISSION
                self.get_logger().info("Target depth reached.")

    def timer_callback(self):
        msg = String()
        health_str = f"Batt: {self.battery_voltage}V | Leak: {'RED' if self.leak_detected else 'OK'}"
        msg.data = f'[{self.state.name}] Depth: {self.current_depth:.2f}m | {health_str}'
        self.status_pub.publish(msg)
        
        if self.state == MissionState.STANDBY:
            self.state = MissionState.DIVING
            self.get_logger().info("Mission Started: Diving.")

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
