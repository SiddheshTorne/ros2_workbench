#!/usr/bin/env python3
import rclpy
import random
from rclpy.node import Node
from turtlesim.srv import Spawn
from std_msgs.msg import String

class TurtleSpawnerRemover(Node):
    def __init__(self):
        super().__init__("turtle_spawner_remover")
        self.turtle_spawn_client = self.create_client(Spawn, "spawn")
        self.locate_publisher_ = self.create_publisher(String, "turtle_data", 10)
        self.timer_ = self.create_timer(2.0, self.turtle_spawner)
        self.get_logger().info("Turtle will start spawing")

    def turtle_spawner(self):
        while not self.turtle_spawn_client.wait_for_service(1.0):
            self.get_logger().warn("Waiting for Spawn server...")

        request = Spawn.Request()
        self.x_random = random.uniform(2, 9.5)
        self.y_random = random.uniform(2, 9.5)
        theta_random = random.uniform(0.0, 360.0)
        request.x = self.x_random
        request.y = self.y_random
        request.theta = theta_random

        future = self.turtle_spawn_client.call_async(request)
        future.add_done_callback(self.callback_call_turtle_spawner)

    def callback_call_turtle_spawner(self, future):
        response = future.result()
        self.get_logger().info("Spawned:" +str(response.name))

        new_msg = String()
        new_msg.data = f"{response.name}, {self.x_random}, {self.y_random}"
        self.locate_publisher_.publish(new_msg)

def main(args=None):
    rclpy.init(args=args)
    node = TurtleSpawnerRemover()
    rclpy.spin(node)
    rclpy.shutdown()
    
    if __name__ == "__main__":
        main()