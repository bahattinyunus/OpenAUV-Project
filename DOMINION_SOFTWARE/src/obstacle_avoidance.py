#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from vision_msgs.msg import Detection2DArray
from geometry_msgs.msg import Vector3
from std_msgs.msg import String

class ObstacleAvoidanceNode(Node):
    """
    OpenAUV Obstacle Avoidance Node
    -------------------------------
    Subscribes to vision detections and calculates a reactive avoidance vector.
    If an obstacle (buoy/gate-pillar) is detected in the central path, 
    it generates a steering offset.
    """
    def __init__(self):
        super().__init__('obstacle_avoidance')
        
        # Parameters
        self.declare_parameter('safety_margin_px', 100.0) # pixels from center
        self.declare_parameter('avoidance_intensity', 0.5)
        
        # Subscribers
        self.vision_sub = self.create_subscription(Detection2DArray, 'auv/vision/detections', self.vision_callback, 10)
        
        # Publishers
        self.avoidance_pub = self.create_publisher(Vector3, 'auv/control/avoidance_offset', 10)
        self.status_pub = self.create_publisher(String, 'auv/control/avoidance_status', 10)
        
        self.get_logger().info("Reactive Obstacle Avoidance Engine Online.")

    def vision_callback(self, msg):
        avoidance_vec = Vector3()
        avoidance_active = False
        
        for detection in msg.detections:
            # Check if detection is an obstacle (orange_gate or buoy)
            # For simplicity, we assume anything in the way needs avoiding
            
            obj_x = detection.bbox.center.position.x
            img_center_x = 320.0 # Assuming 640x480 resolution
            
            offset_x = obj_x - img_center_x
            
            if abs(offset_x) < self.get_parameter('safety_margin_px').value:
                # Obstacle is too close to the center path!
                avoidance_active = True
                
                # If obstacle is on the right, steer left (-X), and vice versa
                if offset_x >= 0:
                    avoidance_vec.y = -self.get_parameter('avoidance_intensity').value # Steer Left
                else:
                    avoidance_vec.y = self.get_parameter('avoidance_intensity').value # Steer Right
        
        if avoidance_active:
            self.avoidance_pub.publish(avoidance_vec)
            
            status = String()
            status.data = f"AVOIDING OBSTACLE | Steering Offset: {avoidance_vec.y:.2f}"
            self.status_pub.publish(status)
            self.get_logger().warn(f"Collision Course Detected! Maneuvering: {status.data}")

def main(args=None):
    rclpy.init(args=args)
    node = ObstacleAvoidanceNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
