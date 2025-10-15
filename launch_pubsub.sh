#!/bin/bash

# Simple launch script for publisher and subscriber
echo "Launching Temperature Publisher and Subscriber..."

cd /workspace/clean_ros2_workspace
source install/setup.bash

# Start publisher in background
echo "Starting Temperature Publisher..."
/workspace/clean_ros2_workspace/install/temp_control/bin/temperature_publisher &
PUBLISHER_PID=$!

# Wait a moment for publisher to start
sleep 1

# Start subscriber in background  
echo "Starting Temperature Subscriber..."
/workspace/clean_ros2_workspace/install/temp_control/bin/temperature_subscriber &
SUBSCRIBER_PID=$!

echo "Both nodes are running!"
echo "Publisher PID: $PUBLISHER_PID"
echo "Subscriber PID: $SUBSCRIBER_PID"
echo "Press Ctrl+C to stop both nodes"

# Function to cleanup on exit
cleanup() {
    echo "Stopping nodes..."
    kill $PUBLISHER_PID $SUBSCRIBER_PID 2>/dev/null
    exit 0
}

# Set trap to cleanup on Ctrl+C
trap cleanup SIGINT

# Wait for processes
wait