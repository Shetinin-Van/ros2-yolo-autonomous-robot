import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image, Joy
from cv_bridge import CvBridge
import cv2
import os
from datetime import datetime

class CameraViewer(Node):
    def __init__(self):
        super().__init__('camera_viewer')
        self.image_sub = self.create_subscription(Image, '/camera/rgb/image_raw', self.image_callback, 10)
        self.joy_sub = self.create_subscription(Joy, '/joy', self.joy_callback, 10)
        
        self.bridge = CvBridge()
        self.save_requested = False
        self.save_button_index = 1
        self.prev_button_state = 0
        
        self.save_dir = os.path.expanduser('~/mlproject_ws/dataset/images')
        os.makedirs(self.save_dir, exist_ok=True)
        
        self.running = True

    def joy_callback(self, msg):
        if len(msg.buttons) > self.save_button_index:
            current_state = msg.buttons[self.save_button_index]
            if current_state == 1 and self.prev_button_state == 0:
                self.save_requested = True
            self.prev_button_state = current_state

    def image_callback(self, msg):
        if not self.running:
            return
            
        try:
            cv_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
            cv2.imshow("Dataset Collector", cv_image)
            
            if self.save_requested:
                time_str = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]
                filename = os.path.join(self.save_dir, f"frame_{time_str}.jpg")
                cv2.imwrite(filename, cv_image)
                self.get_logger().info(f"Сохранено: {filename}")
                self.save_requested = False
                
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q') or key == ord('Q'):
                self.get_logger().info("Выход...")
                self.running = False
                cv2.destroyAllWindows()
                
        except Exception as e:
            self.get_logger().error(f"Ошибка: {e}")

def main(args=None):
    rclpy.init(args=args)
    node = CameraViewer()
    
    try:
        while rclpy.ok() and node.running:
            rclpy.spin_once(node, timeout_sec=0.1)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        cv2.destroyAllWindows()
        if rclpy.ok():
            rclpy.shutdown()

if __name__ == '__main__':
    main()