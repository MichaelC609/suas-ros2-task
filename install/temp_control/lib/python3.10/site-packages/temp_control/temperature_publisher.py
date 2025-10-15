#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class TemperaturePublisher(Node):
    def __init__(self):
        super().__init__('temperature_publisher')
        self.publisher_ = self.create_publisher(Float32, 'temperature', 10)
        timer_period = 1.0  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.current_temperature = 20.0  # Starting temperature
        self.published_once = False

    def timer_callback(self):
        # Keep temperature constant so subscriber gets the same value
        # Comment out the fluctuation for consistent temperature
        # self.current_temperature += random.uniform(-2.0, 2.0)
        # if self.current_temperature < 15.0:
        #     self.current_temperature = 15.0
        # elif self.current_temperature > 35.0:
        #     self.current_temperature = 35.0
        
        msg = Float32()
        msg.data = self.current_temperature
        self.publisher_.publish(msg)
        
        # Only print once
        if not self.published_once:
            self.get_logger().info(f'Publishing temperature: {self.current_temperature:.2f}°C')
            self.published_once = True


def main(args=None):
    rclpy.init(args=args)
    temperature_publisher = TemperaturePublisher()
    
    try:
        rclpy.spin(temperature_publisher)
    except KeyboardInterrupt:
        pass
    
    temperature_publisher.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()