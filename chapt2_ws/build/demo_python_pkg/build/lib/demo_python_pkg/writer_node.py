import rclpy  # 导入ROS2客户端库
from rclpy.node import Node  # 导入节点基类

from demo_python_pkg.person_node import PersonNode  

class WriterNode(PersonNode):
    def __init__(self, node_name: str, name: str, age: int, book: str):
        super().__init__(node_name=node_name, name=name, age=age)
        self.book = book  # 存储书籍信息
        
    def eat(self, food_name: str):
        # 使用info级别日志输出信息
        self.get_logger().info(f"{self.name} ({self.age}岁), 爱吃{food_name}, 写了《{self.book}》")

def main(args=None):
    # 初始化rclpy
    rclpy.init(args=args)
    
    # 创建节点实例（使用唯一节点名称）
    node = WriterNode(
        node_name='writer_node',  # 添加节点名称
        name='张三',
        age=18,
        book="论快速入狱"
    )
    
    # 调用自定义方法
    node.eat("鱼香肉丝")
    
    # 保持节点运行
    rclpy.spin(node)
    
    # 关闭rclpy
    rclpy.shutdown()

# 标准入口点
if __name__ == '__main__':
    main()
