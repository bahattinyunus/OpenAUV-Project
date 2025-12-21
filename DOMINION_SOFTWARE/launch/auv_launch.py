from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    """
    OpenAUV Operasyonel Başlatma Dosyası.
    Tüm Dominion düğümlerini tek bir komutla ayağa kaldırır.
    """
    return LaunchDescription([
        # Çekirdek Düğüm
        Node(
            package='openauv',
            executable='auv_core_node.py',
            name='core_logic',
            output='screen'
        ),
        # PID Kontrolcü
        Node(
            package='openauv',
            executable='pid_controller.py',
            name='stability_control',
            output='screen'
        ),
        # Sensör Füzyonu
        Node(
            package='openauv',
            executable='sensor_fusion.py',
            name='navigator',
            output='screen'
        ),
        # Görsel Algılama (YOLOv11)
        Node(
            package='openauv',
            executable='visual_perception.py',
            name='vision_engine',
            output='screen',
            parameters=[{'confidence_threshold': 0.7}]
        ),
        # Engel Sakınma (Obstacle Avoidance)
        Node(
            package='openauv',
            executable='obstacle_avoidance.py',
            name='pilot_assistant',
            output='screen',
            parameters=[{'safety_margin_px': 120.0}]
        ),
    ])
