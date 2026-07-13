import rclpy
import math
from rclpy.node import Node

from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry

class Circle(Node):

    def __init__(self):
        super().__init__("circle")
        self.time = 0.0

        # Publisher: send velocity commands
        self.publisher = self.create_publisher(
            Twist,
            "/model/vehicle_blue/cmd_vel",
            10
        )

        # Subscriber: receive odometry
        self.subscription = self.create_subscription(
            Odometry,
            "/model/vehicle_blue/odometry",
            self.odom_callback,
            10
        )

        # Run the controller every 0.1 seconds
        self.timer = self.create_timer(
            0.1,
            self.draw_circle
        )

        self.get_logger().info("Circle Started")

    def odom_callback(self, msg):
        # Save the robot's current position
        self.robot_x = msg.pose.pose.position.x
        self.robot_y = msg.pose.pose.position.y

    def draw_circle(self):
        msg = Twist()

        # Move forward
        msg.linear.x = 2.0

        # Change turning speed to create an oval
        msg.angular.z = 1.0 + 0.8 * math.sin(self.time)

        self.publisher.publish(msg)

        self.time += 0.1


def main(args=None): 
    rclpy.init(args=args) 
    node = Circle() 
    rclpy.spin(node) 
    node.destroy_node() 
    rclpy.shutdown()

if __name__ == "__main__": 
    main()

