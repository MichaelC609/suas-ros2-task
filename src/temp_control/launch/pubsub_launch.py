#!/usr/bin/env python3

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='temp_control',
            executable='temperature_publisher',
            name='temperature_publisher',
            output='screen',
            prefix=['python3']
        ),
        Node(
            package='temp_control',
            executable='temperature_subscriber', 
            name='temperature_subscriber',
            output='screen',
            prefix=['python3']
        ),
    ])