#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from vision_msgs.msg import Detection2DArray, Detection2D, ObjectHypothesisWithPose

class VisualPerceptionNode(Node):
    """
    OpenAUV Visual Perception Node (Simulated YOLOv11)
    -------------------------------------------------
    This node simulates object detection (Gates, Buoys, Markers)
    and publishes Detection2DArray messages.
    """
    def __init__(self):
        super().__init__('visual_perception')
        
        # Parameters
        self.declare_parameter('confidence_threshold', 0.6)
        self.declare_parameter('camera_frame', 'front_cam_optical')
        
        # Publishers
        self.detection_pub = self.create_publisher(Detection2DArray, 'auv/vision/detections', 10)
        self.status_pub = self.create_publisher(String, 'auv/vision/status', 10)
        
        # Timer for simulated detections (5Hz)
        self.timer = self.create_timer(0.2, self.timer_callback)
        
        self.get_logger().info("YOLOv11 Simulation Engine Initialized (Virtual Device: NVIDIA Jetson Orin)")

    def timer_callback(self):
        # Simulated Detection: A Gate and a Marker
        msg = Detection2DArray()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = self.get_parameter('camera_frame').value
        
        # 1. Gate Detection
        gate = Detection2D()
        hyp = ObjectHypothesisWithPose()
        hyp.hypothesis.class_id = "orange_gate"
        hyp.hypothesis.score = 0.92
        gate.results.append(hyp)
        # Mock bounding box
        gate.bbox.center.position.x = 320.0
        gate.bbox.center.position.y = 240.0
        gate.bbox.size_x = 150.0
        gate.bbox.size_y = 100.0
        
        msg.detections.append(gate)
        
        self.detection_pub.publish(msg)
        
        # Status heartbeat
        status = String()
        status.data = "Vision System: ACTIVE | Inferencing: 18ms"
        self.status_pub.publish(status)

def main(args=None):
    rclpy.init(args=args)
    node = VisualPerceptionNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().info("Shutting down vision engine.")
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
