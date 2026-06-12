#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.msg import String

class RobotNewsSubscriber(Node):

    def __init__(self):
        super().__init__("robot_news_subcriber")
        self.subscriber_ = self.create_subscription(String, "robot_news", self.news_subcriber_callback, 10)

    def news_subcriber_callback(self, msg: String):
        self.get_logger().info("Listening:"+ msg.data)


def main(args = None):
    rclpy.init(args=args)
    node = RobotNewsSubscriber()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()