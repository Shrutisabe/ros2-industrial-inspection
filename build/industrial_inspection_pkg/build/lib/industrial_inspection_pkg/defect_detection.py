
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from std_msgs.msg import String
from cv_bridge import CvBridge
import cv2


class DefectDetection(Node):

    def __init__(self):
        super().__init__('defect_detection')

        self.bridge = CvBridge()

        self.subscription = self.create_subscription(
            Image,
            '/inspection/processed_image',
            self.detect_defects,
            10
        )

        self.publisher = self.create_publisher(
            String,
            '/inspection/defect_result',
            10
        )

        self.get_logger().info('Defect Detection Node Started')

    def detect_defects(self, msg):

        image = self.bridge.imgmsg_to_cv2(
            msg,
            desired_encoding='mono8'
        )

        _, threshold = cv2.threshold(
            image,
            100,
            255,
            cv2.THRESH_BINARY_INV
        )

        contours, _ = cv2.findContours(
            threshold,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        defect_count = 0

        for contour in contours:

            area = cv2.contourArea(contour)

            if area > 100:
                defect_count += 1

        result = String()

        if defect_count > 0:
            result.data = f'DEFECT DETECTED: {defect_count}'
        else:
            result.data = 'NO DEFECT DETECTED'

        self.publisher.publish(result)

        self.get_logger().info(result.data)


def main(args=None):

    rclpy.init(args=args)

    node = DefectDetection()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
