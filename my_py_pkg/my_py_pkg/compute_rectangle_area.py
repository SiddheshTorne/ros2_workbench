#! /usr/bin/env python3
import rclpy
from rclpy.node import Node
from my_robot_interfaces.srv import ComputeRectangleArea

class ComputeRectangleAreaNode(Node):

    def __init__(self):
        super().__init__("compute_rectangle_area")
        self.server_ = self.create_service(ComputeRectangleArea, "compute_rectangle_area",self.callback_compute_rectangle_area)
        self.get_logger().info("Rectangle Area Computation Online.")


    def callback_compute_rectangle_area(self, request:ComputeRectangleArea.Request, response:ComputeRectangleArea.Response):
        response.area = request.length * request.width
        self.get_logger().info(str(request.length) + "*" + str(request.width) + "=" + str(response.area))
        return response
        

def main(args=None):
    rclpy.init(args=args)
    node = ComputeRectangleAreaNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()
