#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class TemperatureSubscriber(Node):
    def __init__(self):
        super().__init__('temperature_subscriber')
        self.subscription = self.create_subscription(
            Float32,
            'temperature',
            self.listener_callback,
            10)
        self.last_temperature = None
        self.received_once = False

    def listener_callback(self, msg):
        self.last_temperature = msg.data
        
        # Only print once
        if not self.received_once:
            self.get_logger().info(f'Received temperature: {msg.data:.2f}°C')
            self.received_once = True


def main(args=None):
    rclpy.init(args=args)
    temperature_subscriber = TemperatureSubscriber()
    
    try:
        rclpy.spin(temperature_subscriber)
    except KeyboardInterrupt:
        pass
    
    temperature_subscriber.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()