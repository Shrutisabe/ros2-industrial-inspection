
import os
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2


class CameraPublisher(Node):

    def __init__(self):
        super().__init__('camera_publisher')

        self.publisher = self.create_publisher(
            Image,
            '/inspection/image_raw',
            10
        )

        self.bridge = CvBridge()

        self.image_path = os.path.expanduser(
            '~/industrial_vision_inspection/dataset/good_part.png'
        )

        self.timer = self.create_timer(1.0, self.publish_image)

        self.get_logger().info('Industrial Camera Publisher Started')

    def publish_image(self):

        image = cv2.imread(self.image_path)

        if image is None:
            self.get_logger().error(
                f'Could not load image: {self.image_path}'
            )
            return

        message = self.bridge.cv2_to_imgmsg(image, encoding='bgr8')

        self.publisher.publish(message)

        self.get_logger().info('Inspection image published')


def main(args=None):
    rclpy.init(args=args)

    node = CameraPublisher()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
