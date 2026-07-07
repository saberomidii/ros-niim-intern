import math

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class EllipseDrawer(Node):

    def __init__(self):
        super().__init__('ellipse_drawer')

        self.publisher_ = self.create_publisher(
            Twist,
            '/turtle1/cmd_vel',
            10
        )

        self.timer = self.create_timer(
            0.01,
            self.timer_callback
        )

        self.t = 0.0

        # ellipse size
        self.a = 2   # horizontal radius
        self.b = 1.0   # vertical radius

        # how fast around ellipse
        self.w = 1.0


    def timer_callback(self):

        msg = Twist()

        # ellipse velocity
        dx = -self.a * self.w * math.sin(self.t)    #delta 
        dy =  self.b * self.w * math.cos(self.t)

        # speed
        V = math.sqrt(dx**2 + dy**2)

        # heading of ellipse tangent
        theta = math.atan2(dy, dx)


        # curvature of ellipse
        ddx = -self.a * self.w**2 * math.cos(self.t)
        ddy = -self.b * self.w**2 * math.sin(self.t)

        # angular velocity
        u = (dx * ddy - dy * ddx) / (V**2)


        msg.linear.x = V
        msg.angular.z = u

        self.publisher_.publish(msg)

        self.t += 0.01



def main(args=None):

    rclpy.init(args=args)

    node = EllipseDrawer()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()
