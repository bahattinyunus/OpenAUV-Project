#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64

class PIDController(Node):
    """
    OpenAUV Hassas PID Kontrol Katmanı.
    Bu düğüm, hedeflenen derinlik veya yönelim ile mevcut durum arasındaki hatayı hesaplayarak
    motorlara itki komutu gönderir.
    """
    def __init__(self):
        super().__init__('pid_controller')
        
        # PID Parametreleri (Ayar gerektirir)
        self.kp = 1.5
        self.ki = 0.05
        self.kd = 0.3
        
        self.setpoint = 0.0
        self.integral = 0.0
        self.previous_error = 0.0
        
        # Subscriber & Publisher
        self.sub_state = self.create_subscription(Float64, 'auv/state', self.state_callback, 10)
        self.pub_thrust = self.create_publisher(Float64, 'auv/thrust_cmd', 10)
        
        self.get_logger().info('OpenAUV PID Kontrolcü Yayına Başladı...')

    def state_callback(self, msg):
        error = self.setpoint - msg.data
        
        # Integral hesabı (Wind-up koruması eklenmeli)
        self.integral += error
        
        # Türev hesabı
        derivative = error - self.previous_error
        
        # PID Çıkışı
        output = (self.kp * error) + (self.ki * self.integral) + (self.kd * derivative)
        
        # Komutu yayınla
        cmd = Float64()
        cmd.data = output
        self.pub_thrust.publish(cmd)
        
        self.previous_error = error
        
        # self.get_logger().info(f'Hata: {error:.2f}, Çıktı: {output:.2f}')

def main(args=None):
    rclpy.init(args=args)
    node = PIDController()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
