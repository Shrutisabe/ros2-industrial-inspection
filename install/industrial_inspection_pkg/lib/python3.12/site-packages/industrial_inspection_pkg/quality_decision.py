
import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class QualityDecision(Node):

    def __init__(self):
        super().__init__('quality_decision')

        self.subscription = self.create_subscription(
            String,
            '/inspection/defect_result',
            self.make_decision,
            10
        )

        self.publisher = self.create_publisher(
            String,
            '/inspection/quality_result',
            10
        )

        self.get_logger().info('Quality Decision Node Started')

    def make_decision(self, msg):

        result = String()

        if msg.data == 'NO DEFECT DETECTED':
            result.data = 'PASS'
        else:
            result.data = 'FAIL'

        self.publisher.publish(result)

        self.get_logger().info(
            f'Quality Decision: {result.data}'
        )


def main(args=None):

    rclpy.init(args=args)

    node = QualityDecision()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
