import rclpy
from rclpy.node import Node
from gazebo_msgs.srv import SpawnEntity
import os
import random
import time

class RandomSpawner(Node):
    def __init__(self):
        super().__init__('random_spawner')
        self.cli = self.create_client(SpawnEntity, '/spawn_entity')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Ожидание /spawn_entity')

        self.req = SpawnEntity.Request()
        self.pkg_path = os.path.expanduser('~/mlproject_ws/src/loader_simulation/models')

    def spawn_model(self, model_name, x, y, index):
        model_path = os.path.join(self.pkg_path, model_name, 'model.sdf')

        with open(model_path, 'r') as mpath:
            sdf_content = mpath.read()

        self.req.name = f'{model_name}_{random.randint(1,99)}_{index}'
        self.req.xml = sdf_content
        self.req.initial_pose.position.x = float(x)
        self.req.initial_pose.position.y = float(y)
        self.req.initial_pose.position.z = 0.5

        self.get_logger().info(f'Спавн {model_name} в ({x:.2f}, {y:.2f})')

        self.future = self.cli.call_async(self.req)
        rclpy.spin_until_future_complete(self, self.future)

        if self.future.result() is not None:
            self.get_logger().info(f'Успешный спавн {model_name}')
        else:
            self.get_logger().info(f'Ошибка при спавне {model_name}')

        time.sleep(0.5)

def main(args=None):
    rclpy.init(args=args)
    node = RandomSpawner()
    models = ['traffic_cone', 'barrel_blue', 'barrel_red', 'sign_stop', 'sign_yield']

    num_models = 100

    node.get_logger().info(f'Случайный спавн объектов в количестве: {num_models}') 

    for i in range(num_models):
        model = random.choice(models)
        x = random.uniform(-50,50)
        y = random.uniform(-50,50)

        node.spawn_model(model, x, y, i)

    node.get_logger().info('спавн завершен')
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main':
    main()
