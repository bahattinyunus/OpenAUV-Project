#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu, FluidPressure
from nav_msgs.msg import Odometry

class SensorFusion(Node):
    """
    OpenAUV Sensör Füzyon Katmanı (Basit EKF Şablonu).
    IMU, Barometre ve DVL verilerini birleştirerek aracın dünya üzerindeki 
    gerçek konumunu ve yönelimini tahmin eder.
    """
    def __init__(self):
        super().__init__('sensor_fusion')
        
        # Abone olunan veriler
        self.imu_sub = self.create_subscription(Imu, 'auv/imu', self.imu_callback, 10)
        self.depth_sub = self.create_subscription(FluidPressure, 'auv/pressure', self.depth_callback, 10)
        
        # Yayınlanan odom verisi
        self.odom_pub = self.create_publisher(Odometry, 'auv/odom', 10)
        
        self.get_logger().info('OpenAUV Sensör Füzyon Modülü Aktif.')

    def imu_callback(self, msg):
        # Oryantasyon verisini işle (Quaternion -> Euler dönüşümü gerekebilir)
        self.get_logger().debug('IMU verisi alındı.')

    def depth_callback(self, msg):
        # Basınç verisinden derinlik (Z-ekseni) hesabı
        # P = rho * g * h
        density = 1025.0 # Tuzlu su yoğunluğu
        gravity = 9.81
        depth = msg.fluid_pressure / (density * gravity)
        self.get_logger().debug(f'Mevcut Derinlik: {depth:.2f} m')

def main(args=None):
    rclpy.init(args=args)
    node = SensorFusion()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
