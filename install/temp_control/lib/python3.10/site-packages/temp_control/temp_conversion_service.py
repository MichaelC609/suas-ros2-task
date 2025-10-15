#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts


class TempConversionService(Node):
    def __init__(self):
        super().__init__('temp_conversion_service')
        self.srv = self.create_service(
            AddTwoInts, 
            'convert_temperature', 
            self.convert_temperature_callback
        )
        self.get_logger().info('Temperature conversion service ready')
        self.get_logger().info('Usage: Send temp*100 as first int, unit (0=C->F, 1=F->C) as second int')

    def convert_temperature_callback(self, request, response):
        # First int is temperature * 100 (to handle decimals)
        # Second int is conversion type: 0 = C->F, 1 = F->C
        input_temp = request.a / 100.0
        conversion_type = request.b
        
        if conversion_type == 0:
            # Convert Celsius to Fahrenheit
            converted_temp = (input_temp * 9.0 / 5.0) + 32.0
            unit_from, unit_to = 'C', 'F'
        elif conversion_type == 1:
            # Convert Fahrenheit to Celsius
            converted_temp = (input_temp - 32.0) * 5.0 / 9.0
            unit_from, unit_to = 'F', 'C'
        else:
            self.get_logger().error(f'Invalid conversion type: {conversion_type}. Use 0 (C->F) or 1 (F->C).')
            converted_temp = input_temp
            unit_from = unit_to = '?'
        
        # Return converted temperature * 100 (as integer)
        response.sum = int(converted_temp * 100)
        
        self.get_logger().info(
            f'Converting {input_temp:.2f}°{unit_from} to {converted_temp:.2f}°{unit_to}'
        )
        
        return response


def main(args=None):
    rclpy.init(args=args)
    conversion_service = TempConversionService()
    
    try:
        rclpy.spin(conversion_service)
    except KeyboardInterrupt:
        pass
    
    conversion_service.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()