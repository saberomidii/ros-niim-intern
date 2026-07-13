import rclpy
import math
from rclpy.node import Node

from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry

class SetPoint():
    def __init__(self, x_pos, y_pos):
        self.x_pos = x_pos
        self.y_pos = y_pos

global continueProgram
continueProgram = True

class PController(Node):

    def __init__(self):
        super().__init__("p_controller")
        self.goal_reached = False

        # Goal position (meters)
        self.goal_x = setpoint1.x_pos
        self.goal_y = setpoint1.y_pos

        # Linear PI gains
        self.Kp_linear = 0.4
        self.Ki_linear = 0.0

        # Angular PI gains
        self.Kp_angular = 1.2
        self.Ki_angular = 0.0

        # Integral errors
        self.linear_error_sum = 0.0
        self.angular_error_sum = 0.0

        # Integral limits (anti-windup)
        self.max_linear_integral = 0.5
        self.max_angular_integral = 0.5

        # Controller timestep
        self.dt = 0.1

        # Current robot position
        self.robot_x = 0.0
        self.robot_y = 0.0
        self.robot_yaw = 0.0

        #Previous position
        self.last_x = 0.0
        self.last_y = 0.0
        self.robot_velocity = 0.0
        self.robot_velocity_filtered = 0.0
        self.previous_speed = 0.0
        self.max_acceleration = 0.2
        self.max_deceleration = 1.0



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
        # Save the robot's current position
        self.robot_x = msg.pose.pose.position.x
        self.robot_y = msg.pose.pose.position.y

        #Orientation quaternion
        q = msg.pose.pose.orientation

        # Convert quaternion to yaw
        sin_yaw = 2.0 * (q.w * q.z + q.x * q.y)
        cos_yaw = 1.0 - 2.0 * (q.y * q.y + q.z * q.z)
        self.robot_yaw = math.atan2(sin_yaw, cos_yaw)

        #Velocity damping
        dx = self.robot_x - self.last_x
        dy = self.robot_y - self.last_y

        velocity = math.sqrt(dx**2 + dy**2) / self.dt
        self.robot_velocity_filtered = (
            0.8 * self.robot_velocity_filtered
            + 0.2 * velocity
        )

        self.last_x = self.robot_x
        self.last_y = self.robot_y

    def control_loop(self):

        # Calculate error
        dx = self.goal_x - self.robot_x
        dy = self.goal_y - self.robot_y

        # Calculate distance using pythagorean
        distance = math.sqrt(dx**2 + dy**2)

        #Desired Angle and error
        target_angle = math.atan2(dy, dx)
        angle_error = target_angle - self.robot_yaw
        angle_error = math.atan2(
            math.sin(angle_error),
            math.cos(angle_error)
        )


        
        # ---- Linear PI Controller ----
        if distance < 3.0:
            self.linear_error_sum += distance * self.dt
        self.linear_error_sum = max(
            min(self.linear_error_sum, self.max_linear_integral),
            -self.max_linear_integral
        )
        if distance < 0.5:
            self.linear_error_sum *= 0.5
        linear_speed = (
            self.Kp_linear * distance
            + self.Ki_linear * self.linear_error_sum
        )
        if distance < 0.75:
            linear_speed *= distance / 0.75
        linear_speed -= 0.4 * self.robot_velocity_filtered



        # ---- Angular PI Controller ----
        if abs(angle_error) > 0.05:
            self.angular_error_sum += angle_error * self.dt

        self.angular_error_sum = max(
            min(self.angular_error_sum, self.max_angular_integral),
            -self.max_angular_integral
        )
        angular_speed = (
            self.Kp_angular * angle_error
            + self.Ki_angular * self.angular_error_sum
        )
        if abs(angle_error) > 0.25:
            linear_speed = 0.0



        # Speed limits
        max_speed = min(1.0, distance * 0.3)
        min_speed = 0.1

        linear_speed = min(linear_speed, max_speed)
        if distance > 0.15:
            linear_speed = max(linear_speed, min_speed)
        else:
            linear_speed = 0.0

        speed_change = linear_speed - self.previous_speed
        if speed_change > self.max_acceleration:
            linear_speed = self.previous_speed + self.max_acceleration

        elif speed_change < -self.max_deceleration:
            linear_speed = self.previous_speed - self.max_deceleration

        self.previous_speed = linear_speed

        angular_speed = max(min(angular_speed, 2.0), -2.0)

        msg = Twist()



        # Send controller outputs
        msg.linear.x = linear_speed
        msg.angular.z = angular_speed

        # Stop at goal
        if distance < 0.15:
            msg.linear.x = 0.0
            msg.angular.z = 0.0

            self.publisher.publish(msg)

            self.goal_reached = True
            return
        
        self.publisher.publish(msg)

def main(args=None):
    rclpy.init(args=args)

    node = PController()

    while rclpy.ok() and not node.goal_reached:
        rclpy.spin_once(node, timeout_sec=0.1)

    node.destroy_node()
    rclpy.shutdown()


while continueProgram:

    userInput = input("Enter (x, y) Coordinates:")
    x, y = userInput.split(",")
    setpoint1 = SetPoint(float(x), float(y))

    main()

    answer = input("Would you like to continue? (y/n): ")

    if answer.lower() == "n":
        continueProgram = False