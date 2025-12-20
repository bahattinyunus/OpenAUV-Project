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
    ])
