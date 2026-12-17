import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class HelloRobot(Node):

    def __init__(self):
        super().__init__('hello_robot')

        self.publisher = self.create_publisher(
            String, '/robot_message', 10
        )

        self.timer = self.create_timer(
            1.0, self.publish_message
        )

    def publish_message(self):

        msg = String()
        msg.data = "Hello Robot!"

        self.publisher.publish(msg)

        self.get_logger().info(f'Published: {msg.data}')


def main(args=None):

    rclpy.init(args=args)

    node = HelloRobot()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()