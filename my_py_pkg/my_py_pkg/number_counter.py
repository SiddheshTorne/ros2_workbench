#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.msg import Int64
from example_interfaces.srv import SetBool

class NumberCounterNode(Node):
    def __init__(self):
        super().__init__("number_counter")
        self.counter_ = 0
        self.publisher_ = self.create_publisher(Int64, "number_count", 10)
        self.subscriber_ = self.create_subscription(Int64, "number", self.number_count, 10)
        self.server_ = self.create_service(SetBool,"reset_counter", self.callback_reset_counter)
        self.get_logger().info("The subscriber is now online")

    def number_count(self, msg):
        self.counter_ += msg.data
        new_msg = Int64()
        new_msg.data = self.counter_
        self.get_logger().info("Number* :" +str(new_msg.data))
        self.publisher_.publish(new_msg)

    def callback_reset_counter(self, request, response):
         if request.data == True:
              self.counter_ = 0
              response.success = True
              response.message = "Counter has been reset to 0"
         else:
              response.success = False
              response.message = "Reset rejected (request was False)"
         return response 
        

    
def main(args=None):
        rclpy.init(args=args)
        node = NumberCounterNode()
        rclpy.spin(node)
        rclpy.shutdown()

if __name__ == "__main__":
     main()