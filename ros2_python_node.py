import rclpy
from rclpy.node import Node

def main():
    rclpy.init() # 初始化
    node = Node('python_node')
    node.get_logger().info('你好Python节点!')
    rclpy.spin(node)
    rclpy.shutdown()
    
if __name__ == '__main__':
    main()