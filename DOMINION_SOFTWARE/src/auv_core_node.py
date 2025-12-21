import rclpy
from rclpy.node import Node
from std_msgs.msg import String, Float64
from sensor_msgs.msg import Imu, FluidPressure
from enum import Enum
import sys
import os

# Internal import for PID
sys.path.append(os.path.dirname(__file__))
from pid_controller import PIDController

class MissionState(Enum):
    STANDBY = 0
    DIVING = 1
    MISSION = 2
    SURFACING = 3
    EMERGENCY = 4

class AUVCoreNode(Node):
    """
    OpenAUV Core Node
    -----------------
    Manages mission states, depth control via PID, and system health.
    """
    def __init__(self):
        super().__init__('auv_core_node')
        
        # Parameters
        self.declare_parameter('mission_name', 'Deep_Search_2025')
        self.declare_parameter('target_depth', 2.0) # Meters
        
        # State Management
        self.state = MissionState.STANDBY
        
        # PID Controller for Depth
        # Kp=10.0, Ki=0.1, Kd=5.0 (Tuned for water resistance simulation)
        self.depth_pid = PIDController(kp=15.0, ki=0.5, kd=8.0, 
                                       setpoint=self.get_parameter('target_depth').value,
                                       output_limits=(-100, 100)) # Thruster %
        
        # Publishers
        self.status_pub = self.create_publisher(String, 'auv/status', 10)
        self.thruster_pub = self.create_publisher(Float64, 'auv/thruster_cmd', 10)
        
        # Subscribers
        self.imu_sub = self.create_subscription(Imu, 'auv/imu', self.imu_callback, 10)
        self.pressure_sub = self.create_subscription(FluidPressure, 'auv/pressure', self.pressure_callback, 10)
        
        # Timers
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.control_timer = self.create_timer(0.1, self.control_loop) # 10Hz Control
        
        self.current_depth = 0.0
        self.get_logger().info('OpenAUV Core Node initialized. System: STANDBY.')

    def imu_callback(self, msg):
        # Placeholder for orientation processing
        pass

    def pressure_callback(self, msg):
        # Density of fresh water ~997 kg/m^3
        self.current_depth = (msg.fluid_pressure - 101325.0) / (997 * 9.80665)

    def control_loop(self):
        if self.state == MissionState.DIVING or self.state == MissionState.MISSION:
            thruster_output = self.depth_pid.compute(self.current_depth)
            
            msg = Float64()
            msg.data = thruster_output
            self.thruster_pub.publish(msg)
            
            # Transition logic
            if self.state == MissionState.DIVING and abs(self.current_depth - self.depth_pid.setpoint) < 0.1:
                self.state = MissionState.MISSION
                self.get_logger().info("Target depth reached. Transitioning to MISSION state.")

    def timer_callback(self):
        msg = String()
        msg.data = f'Mission: {self.get_parameter("mission_name").value} - State: {self.state.name} - Depth: {self.current_depth:.2f}m'
        self.status_pub.publish(msg)
        
        # Simple auto-start logic for demo
        if self.state == MissionState.STANDBY:
            self.state = MissionState.DIVING
            self.get_logger().info("Initiating DIVE sequence...")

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
