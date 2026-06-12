#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rclpy.parameter import Parameter
from example_interfaces.msg import Int64
# 1. Import the parameter result interface message type
from rcl_interfaces.msg import SetParametersResult

class NumberPublisherNode(Node):
    def __init__(self):
        super().__init__("number_publisher")
        self.declare_parameter("number", 2)
        self.declare_parameter("timer_period", 1.0)
        self.number_ = self.get_parameter("number").value
        self.timer_period_ = self.get_parameter("timer_period").value
        self.add_on_set_parameters_callback(self.parameters_callback)

        self.publisher_ = self.create_publisher(Int64, "number", 10)
        self.timer_ = self.create_timer(self.timer_period_, self.number)
        self.get_logger().info("Number Publisher Online.")

    def number(self):
        msg = Int64()
        msg.data = self.number_
        self.publisher_.publish(msg)

    def parameters_callback(self, params: list[Parameter]):
        # 2. Initialize the result object and assume success
        result = SetParametersResult()
        result.successful = True
        
        for param in params:
            if param.name == "number":
                self.number_ = param.value
                self.get_logger().info(f"Parameter 'number' dynamically updated to: {self.number_}")
            

        # 3. CRITICAL: Return the result object back to the ROS 2 core
        return result


def main(args = None):
    rclpy.init(args=args)
    node = NumberPublisherNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()