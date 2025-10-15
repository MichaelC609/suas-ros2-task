from setuptools import setup

package_name = 'temp_control'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/temp_system_launch.py', 'launch/pubsub_launch.py']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='user',
    maintainer_email='user@todo.todo',
    description='Temperature control system',
    license='TODO: License declaration',
    entry_points={
        'console_scripts': [
            'temperature_publisher = temp_control.temperature_publisher:main',
            'temperature_subscriber = temp_control.temperature_subscriber:main',
            'temperature_service = temp_control.temperature_service:main',
            'temp_conversion_service = temp_control.temp_conversion_service:main',
            'temp_conversion_client = temp_control.temp_conversion_client:main',
        ],
    },
)