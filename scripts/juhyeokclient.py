#!/usr/bin/env python3
import sys
import rclpy
from rclpy.node import Node
from juhyeok_homework2_pkg.srv import MultiplyTwoInts

class JuhyeokClient(Node):
    def __init__(self):
        super().__init__('juhyeokclient')
        self.client = self.create_client(MultiplyTwoInts, 'juhyeok_multiply')

    def send_request(self, a, b):
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().warn('Service not available, waiting...')

        request = MultiplyTwoInts.Request()
        request.a = a
        request.b = b

        self.get_logger().info(f'Sending a={a}, b={b}')
        future = self.client.call_async(request)
        rclpy.spin_until_future_complete(self, future)

        if future.result() is not None:
            response = future.result()
            self.get_logger().info(
                f'Received response: product={response.product}'
            )
        else:
            self.get_logger().error('Service call failed')

def main(args=None):
    rclpy.init(args=args)

    if len(sys.argv) != 3:
        print("Usage: ros2 run juhyeok_homework2_pkg juhyeokclient.py <a> <b>")
        rclpy.shutdown()
        return

    try:
        a = int(sys.argv[1])
        b = int(sys.argv[2])
    except ValueError:
        print("Arguments must be integers")
        rclpy.shutdown()
        return

    node = JuhyeokClient()
    node.send_request(a, b)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
