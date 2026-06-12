#! /usr/bin/env python3
import rclpy
from rclpy.node import Node
from my_robot_interfaces.srv import ComputeRectangleArea
from functools import partial

class ComputeRectangleAreaClientNode(Node):

    def __init__(self):
        super().__init__("compute_rectangle_area_client")
        self.client_ = self.create_client(ComputeRectangleArea, "compute_rectangle_area")
        self.get_logger().info("Rectangle Area Compute is Online.")

    def call_compute_rectangle_area_client(self, length, width):
        while not self.client_.wait_for_service(1.0):
            self.get_logger().info("Waiting for the compute rectangle area server....")
    
        request = ComputeRectangleArea.Request()
        request.length = float(length)
        request.width = float(width)

        future = self.client_.call_async(request)
        future.add_done_callback(partial(self.callback_compute_rectangle_area_client, request=request))
    
    def callback_compute_rectangle_area_client(self, future, request):
        response = future.result()
        self.get_logger().info("Got response: " +str(response.area))
                        
    
def main(args=None):
    rclpy.init(args=args)
    node = ComputeRectangleAreaClientNode()
    node.call_compute_rectangle_area_client(3.0, 4.0)

    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()