#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts
import sys


class TempConversionClient(Node):
    def __init__(self):
        super().__init__('temp_conversion_client')
        self.cli = self.create_client(AddTwoInts, 'convert_temperature')
        
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Service not available, waiting again...')

    def send_request(self, temperature, conversion_type):
        req = AddTwoInts.Request()
        req.a = int(temperature * 100)  # Temperature * 100 to handle decimals
        req.b = conversion_type  # 0 = C->F, 1 = F->C
        
        future = self.cli.call_async(req)
        rclpy.spin_until_future_complete(self, future)
        return future.result()


def main(args=None):
    rclpy.init(args=args)
    
    # Default values for testing
    temperature = 25.0
    conversion_type = 0  # 0 = C->F, 1 = F->C
    
    # Parse command line arguments if provided
    if len(sys.argv) >= 3:
        try:
            temperature = float(sys.argv[1])
            unit = sys.argv[2].upper()
            conversion_type = 0 if unit == 'C' else 1
        except ValueError:
            print("Usage: ros2 run temp_control temp_conversion_client <temperature> <unit>")
            print("Example: ros2 run temp_control temp_conversion_client 25.0 C")
            rclpy.shutdown()
            return
    
    client = TempConversionClient()
    
    try:
        response = client.send_request(temperature, conversion_type)
        if response:
            converted_temp = response.sum / 100.0
            from_unit = 'C' if conversion_type == 0 else 'F'
            to_unit = 'F' if conversion_type == 0 else 'C'
            print(f"Conversion result: {temperature:.2f}°{from_unit} = {converted_temp:.2f}°{to_unit}")
        else:
            print("Service call failed")
    except Exception as e:
        print(f"Error: {e}")
    
    client.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()