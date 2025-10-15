#!/usr/bin/env python3

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='temp_control',
            executable='temperature_publisher',
            name='temperature_publisher',
            output='screen'
        ),
        Node(
            package='temp_control',
            executable='temperature_subscriber',
            name='temperature_subscriber',
            output='screen'
        ),
        Node(
            package='temp_control',
            executable='temperature_service',
            name='temperature_service',
            output='screen'
        ),
        Node(
            package='temp_control',
            executable='temp_conversion_service',
            name='temp_conversion_service',
            output='screen'
        ),
    ])