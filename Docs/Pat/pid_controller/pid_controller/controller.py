import rclpy
import math
from rclpy.node import Node

from nav_msgs.msg import Odometry
from geometry_msgs.msg import Twist


class Controller(Node):

    def __init__(self):
        super().__init__("controller")

        #Set Point
        self.setpoints = [
            (5.0, 0.0),
            (5.0, 5.0),
            (0.0, 5.0),
            (0.0, 0.0)
        ]
        self.current_setpoint = 0
        self.goal_x = self.setpoints[0][0]
        self.goal_y = self.setpoints[0][1]

        self.publisher = self.create_publisher(
            Twist,
            "/model/vehicle_blue/cmd_vel",
            10
        )

        #Proportional Gain
        self.Kp = 0.2 

        #Integral Gain
        self.Ki = 0.005
        self.integral = 0.0
        self.previous_time = self.get_clock().now()

        #Derivative Gain
        self.Kd = 0.05
        self.previous_error = None

        # Angular PID
        self.Kp_angle = 2.0
        self.Ki_angle = 0.0
        self.Kd_angle = 0.1

        self.angle_integral = 0.0
        self.previous_angle_error = None

        self.subscription = self.create_subscription(
            Odometry,
            "/model/vehicle_blue/odometry",
            self.odom_callback,
            10
        )

    def next_setpoint(self): 

        self.current_setpoint += 1

        if self.current_setpoint >= len(self.setpoints):
            return False

        self.goal_x = self.setpoints[self.current_setpoint][0]
        self.goal_y = self.setpoints[self.current_setpoint][1]

        self.integral = 0.0
        self.previous_error = None

        self.angle_integral = 0.0
        self.previous_angle_error = None

        print(
            "Moving to waypoint",
            self.current_setpoint,
            ":",
            self.goal_x,
            self.goal_y
        )

        return True

    def odom_callback(self, msg):
        current_time = self.get_clock().now()

        dt = (current_time - self.previous_time).nanoseconds / 1e9
        if dt == 0:
            return

        x = msg.pose.pose.position.x
        y = msg.pose.pose.position.y

        orientation = msg.pose.pose.orientation

        yaw = math.atan2(
            2.0 * (orientation.w * orientation.z),
            1.0 - 2.0 * (orientation.z * orientation.z)
        )

        # Error Calculating
        error_x = self.goal_x - x
        error_y = self.goal_y - y
        target_angle = math.atan2(
            error_y,
            error_x
        )
        angle_error = target_angle - yaw
        angle_error = math.atan2(
            math.sin(angle_error),
            math.cos(angle_error)
        )



        # Angular PID

        if self.previous_angle_error is None:
            self.previous_angle_error = angle_error
            angle_derivative = 0.0
        else:
            angle_derivative = (
                angle_error - self.previous_angle_error
            ) / dt



        self.angle_integral += angle_error * dt


        self.angle_integral = max(
            min(self.angle_integral, 2),
            -2
        )


        angular_speed = (
            self.Kp_angle * angle_error +
            self.Ki_angle * self.angle_integral +
            self.Kd_angle * angle_derivative
        )
        angular_speed = max(
            min(angular_speed, 1.0),
            -1.0
        )


        self.previous_angle_error = angle_error
        distance_error = math.sqrt(
            error_x**2 + error_y**2
        )
        if distance_error < 0.2:

            print("Reached setpoint!")

            if not self.next_setpoint():

                cmd = Twist()
                cmd.linear.x = 0.0
                cmd.angular.z = 0.0
                self.publisher.publish(cmd)

                print("Mission complete!")

                self.destroy_node()
                return



        if self.previous_error is None:
            derivative = 0.0
        else:
            derivative = (
                distance_error - self.previous_error
            ) / dt
        self.integral += distance_error * dt

        # prevent integral windup
        self.integral = max(
            min(self.integral, 5),
            -5
        )
        linear_speed = (
            self.Kp * distance_error +
            self.Ki * self.integral +
            self.Kd * derivative
        )
        linear_speed = min(linear_speed, 1.0)

        if abs(angle_error) > 1.0:
            linear_speed = 0.0

        elif abs(angle_error) > 0.5:
            linear_speed *= 0.5
        
        current_time = self.get_clock().now()


        self.previous_time = current_time

        print(
            "x =", x,
            "y =", y,
            "yaw =", yaw,
            "distance =", distance_error,
            "angle error =", angle_error,
            "linear =", linear_speed,
            "angular =", angular_speed
        )

        cmd = Twist()

        cmd.linear.x = linear_speed
        cmd.angular.z = angular_speed

        self.publisher.publish(cmd)

        self.previous_error = distance_error


def main():

    rclpy.init()

    node = Controller()

    rclpy.spin(node)


if __name__ == "__main__":
    main()

