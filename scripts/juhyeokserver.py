#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from juhyeok_homework2_pkg.srv import MultiplyTwoInts

class JuhyeokServer(Node):
    def __init__(self):
        super().__init__('juhyeokserver')
        self.srv = self.create_service(
            MultiplyTwoInts,
            'juhyeok_multiply',
            self.multiply_callback
        )
        self.get_logger().info('juhyeokserver ready: waiting for requests...')

    def multiply_callback(self, request, response):
        self.get_logger().info(
            f'Received request: a={request.a}, b={request.b}'
        )
        response.product = request.a * request.b
        self.get_logger().info(
            f'Sending response: product={response.product}'
        )
        return response

def main(args=None):
    rclpy.init(args=args)
    node = JuhyeokServer()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
