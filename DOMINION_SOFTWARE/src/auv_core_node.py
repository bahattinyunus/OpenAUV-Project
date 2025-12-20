#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from sensor_msgs.msg import Imu, FluidPressure

class AUVCoreNode(Node):
    """
    OpenAUV Core Node
    -----------------
    This is a starter template for an AUV control node.
    It demonstrates basic subscriber/publisher patterns for ROS 2.
    """
    def __init__(self):
        super().__init__('auv_core_node')
        
        # Parameters
        self.declare_parameter('mission_name', 'Deep_Search_2025')
        
        # Publishers
        self.status_pub = self.create_publisher(String, 'auv/status', 10)
        
        # Subscribers
        self.imu_sub = self.create_subscription(Imu, 'auv/imu', self.imu_callback, 10)
        self.pressure_sub = self.create_subscription(FluidPressure, 'auv/pressure', self.pressure_callback, 10)
        
        # Timers
        self.timer = self.create_timer(1.0, self.timer_callback)
        
        self.get_logger().info('OpenAUV Core Node initialized and diving...')

    def imu_callback(self, msg):
        # Handle orientation data
        pass

    def pressure_callback(self, msg):
        # Handle depth data
        depth = (msg.fluid_pressure - 101325.0) / (997 * 9.80665)
        # self.get_logger().info(f'Estimated Depth: {depth:.2f} meters')

    def timer_callback(self):
        msg = String()
        msg.data = f'Mission: {self.get_parameter("mission_name").value} - Status: STABLE'
        self.status_pub.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = AUVCoreNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().info('AUV Euthanasia... Returning to surface.')
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
