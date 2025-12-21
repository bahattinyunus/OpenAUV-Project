import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu, FluidPressure
from nav_msgs.msg import Odometry
from geometry_msgs.msg import Quaternion
import sys
import os

# Internal import for utils
sys.path.append(os.path.dirname(__file__))
from sensor_utils import pascals_to_meters, LowPassFilter

class SensorFusion(Node):
    """
    OpenAUV Sensor Fusion Layer
    --------------------------
    Combines IMU, Pressure, and DVL info into a unified Odometry stream.
    """
    def __init__(self):
        super().__init__('sensor_fusion')
        
        # Parameters
        self.declare_parameter('water_density', 997.0)
        self.declare_parameter('odom_frame', 'odom')
        self.declare_parameter('base_frame', 'base_link')
        
        # Filters
        self.depth_filter = LowPassFilter(alpha=0.4)
        
        # State
        self.current_orientation = Quaternion()
        self.current_depth = 0.0
        
        # Subscribers
        self.imu_sub = self.create_subscription(Imu, 'auv/imu', self.imu_callback, 10)
        self.depth_sub = self.create_subscription(FluidPressure, 'auv/pressure', self.depth_callback, 10)
        
        # Publishers
        self.odom_pub = self.create_publisher(Odometry, 'auv/odom', 10)
        
        # Timer for Odom publication (20Hz)
        self.timer = self.create_timer(0.05, self.publish_odom)
        
        self.get_logger().info('OpenAUV Sensor Fusion initialized. Publishing Odometry.')

    def imu_callback(self, msg):
        self.current_orientation = msg.orientation

    def depth_callback(self, msg):
        raw_depth = pascals_to_meters(msg.fluid_pressure, self.get_parameter('water_density').value)
        self.current_depth = self.depth_filter.update(raw_depth)

    def publish_odom(self):
        msg = Odometry()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = self.get_parameter('odom_frame').value
        msg.child_frame_id = self.get_parameter('base_frame').value
        
        msg.pose.pose.position.x = 0.0
        msg.pose.pose.position.y = 0.0
        msg.pose.pose.position.z = -self.current_depth
        
        msg.pose.pose.orientation = self.current_orientation
        
        self.odom_pub.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = SensorFusion()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
