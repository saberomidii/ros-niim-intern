import rclpy
from rclpy.node import Node

from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry


class PController(Node):

    def __init__(self):
        super().__init__("p_controller")

        # Goal position (meters)
        self.goal_x = 5.0

        # Proportional gain
        self.Kp = 0.5

        # Current robot position
        self.robot_x = 0.0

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
            self.control_loop
        )

        self.get_logger().info("P Controller Started")

    def odom_callback(self, msg):
        # Save the robot's current x position
        self.robot_x = msg.pose.pose.position.x

    def control_loop(self):

        # Calculate error
        error = self.goal_x - self.robot_x

        # P Controller
        speed = self.Kp * error

        # Limit speed
        speed = max(min(speed, 1.0), -1.0)

        msg = Twist()

        # Stop when close enough
        if abs(error) < 0.05:
            msg.linear.x = 0.0
            self.get_logger().info("Goal reached!")
        else:
            msg.linear.x = speed

        msg.angular.z = 0.0

        self.publisher.publish(msg)

        self.get_logger().info(
            f"x = {self.robot_x:.2f} | error = {error:.2f} | speed = {speed:.2f}"
        )


def main(args=None):
    rclpy.init(args=args)

    node = PController()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()