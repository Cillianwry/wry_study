import rclpy
from rclpy.node import Node


class PersonNode(Node):
    def __init__(self,node_name: str,name: str,age: int):
        super().__init__(node_name)
        self.name = name
        self.age  = age

    def eat(self,food_name: str):
        """
        方法：吃东西
        :food_name 食物名字

        """
        # print(f"{self.name},{self.age},爱吃{food_name}")
        self.get_logger().info(f"{self.name},{self.age},爱吃{food_name}")
def main():
    rclpy.init()
    node = PersonNode("zhanng3",'张三',16)
    node.eat("鱼香肉丝")
    # node1 = PersonNode('wry',18)
    # node1.eat("西红柿")
    rclpy.spin(node)
    rclpy.shutdown()

