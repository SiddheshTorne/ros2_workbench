#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
from turtlesim.srv import Kill
from std_msgs.msg import String
from collections import deque
import math

class TurtleChaseMovement(Node):
    def __init__(self):

        self.target_x = 0
        self.target_y = 0
        self.hunter_x = 0
        self.hunter_y = 0
        self.hunter_theta = 0
        self.current_x = None
        self.current_y = None
        self.current_name = None

        self.target_queue = deque()

        super().__init__("turtle_chase_movement")
        self.publisher_ = self.create_publisher(Pose, "turtle_locate", 10)
        self.cmd_vel_pub = self.create_publisher(Twist, "/turtle1/cmd_vel", 10)
        self.hunter_sub_ = self.create_subscription(Pose, "/turtle1/pose", self.turtle_chase_locate, 10)
        self.prey_sub_ = self.create_subscription(String, "turtle_data", self.turtle_data_proc, 10)
        self.turtle_kill_client_ = self.create_client(Kill, "kill")
        self.chase_timer_ = self.create_timer(0.5, self.turtle_chase_movement)
        self.get_logger().info("Turtle chase node Online")

    def turtle_data_proc(self, msg):
        raw_data = msg.data
        data_list = raw_data.split(",")
        self.target_name = data_list[0].strip()
        self.target_x = float(data_list[1])
        self.target_y = float(data_list[2])

        self.target_queue.append((self.target_name, self.target_x, self.target_y))
        self.get_logger().info(f"Queued: Name='{self.target_name}', X={self.target_x}, Y={self.target_y}")


    def turtle_chase_locate(self, msg):
        self.hunter_x = msg.x
        self.hunter_y = msg.y
        self.hunter_theta =msg.theta
        self.publisher_.publish(msg)

    def turtle_chase_movement(self):

        new_msg = Twist()

        if self.current_x is None:
            if self.target_queue:
                self.current_name, self.current_x, self.current_y = self.target_queue.popleft()
            else:
                new_msg.linear.x = 0.0
                new_msg.angular.z = 0.0
                self.cmd_vel_pub.publish(new_msg)
                return

        distance_to_prey = math.sqrt((self.current_x - self.hunter_x)**2 + (self.current_y - self.hunter_y)**2)

        angle_to_prey = math.atan2(self.current_y - self.hunter_y , self.current_x - self.hunter_x)
        angle_rot = angle_to_prey - self.hunter_theta
        
        kp_distance = 1.5
        kp_angular = 2.0

        distance_tol = 0.1

        if distance_to_prey > distance_tol:
            new_msg.linear.x = distance_to_prey
            new_msg.angular.z = kp_angular * angle_rot

        else:
            new_msg.linear.x = 0.0
            new_msg.angular.z = 0.0
            
            #killing here
            request = Kill.Request()
            request.name = self.current_name
            self.turtle_kill_client_.call_async(request)


            if self.target_queue:
                self.current_name, self.current_x, self.current_y = self.target_queue.popleft()

            else:
                self.current_x = None
                self.current_y = None
                self.current_name = None

        self.cmd_vel_pub.publish(new_msg)
                

def main(args=None):
    rclpy.init(args=args)
    node = TurtleChaseMovement()
    rclpy.spin(node)
    rclpy.shutdown()
    
if __name__ == "__main__":
    main()

