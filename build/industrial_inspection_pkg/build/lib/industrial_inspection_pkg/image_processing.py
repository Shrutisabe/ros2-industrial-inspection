
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2


class ImageProcessing(Node):

    def __init__(self):
        super().__init__('image_processing')

        self.bridge = CvBridge()

        self.subscription = self.create_subscription(
            Image,
            '/inspection/image_raw',
            self.process_image,
            10
        )

        self.publisher = self.create_publisher(
            Image,
            '/inspection/processed_image',
            10
        )

        self.get_logger().info('Image Processing Node Started')

    def process_image(self, msg):

        frame = self.bridge.imgmsg_to_cv2(
            msg,
            desired_encoding='bgr8'
        )

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        blurred = cv2.GaussianBlur(
            gray,
            (5, 5),
            0
        )

        processed_msg = self.bridge.cv2_to_imgmsg(
            blurred,
            encoding='mono8'
        )

        self.publisher.publish(processed_msg)

        self.get_logger().info('Image processed and published')


def main(args=None):

    rclpy.init(args=args)

    node = ImageProcessing()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
