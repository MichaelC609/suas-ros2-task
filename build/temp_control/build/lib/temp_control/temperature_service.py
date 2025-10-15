#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
from std_srvs.srv import Empty
from example_interfaces.srv import SetBool


class TemperatureService(Node):
    def __init__(self):
        super().__init__('temperature_service')
        
        # Use Empty service for simplicity
        self.srv = self.create_service(SetBool, 'get_temperature', self.get_temperature_callback)
        
        # Subscribe to temperature topic to keep track of current temperature
        self.subscription = self.create_subscription(
            Float32,
            'temperature',
            self.temperature_callback,
            10)
        
        self.current_temperature = 20.0  # Default value
        self.get_logger().info('Temperature service ready')

    def temperature_callback(self, msg):
        self.current_temperature = msg.data

    def get_temperature_callback(self, request, response):
        response.success = True
        response.message = f"Current temperature: {self.current_temperature:.2f}°C"
        self.get_logger().info(f'Serving temperature request: {self.current_temperature:.2f}°C')
        return response


def main(args=None):
    rclpy.init(args=args)
    temperature_service = TemperatureService()
    
    try:
        rclpy.spin(temperature_service)
    except KeyboardInterrupt:
        pass
    
    temperature_service.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()