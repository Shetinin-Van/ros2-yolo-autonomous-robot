import rclpy
from rclpy.node import Node
from gazebo_msgs.srv import SpawnEntity
import os
import random
import time
import math

class RandomSpawner(Node):
    def __init__(self):
        super().__init__('random_spawner')
        self.cli = self.create_client(SpawnEntity, '/spawn_entity')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Ожидание /spawn_entity')

        self.req = SpawnEntity.Request()
        self.pkg_path = os.path.expanduser('~/mlproject_ws/src/loader_simulation/models')

    def spawn_model(self, model_name, x, y, yaw, index):
        model_path = os.path.join(self.pkg_path, model_name, 'model.sdf')

        with open(model_path, 'r') as mpath:
            sdf_content = mpath.read()

        self.req.name = f'{model_name}_{random.randint(1,99)}_{index}'
        self.req.xml = sdf_content
        self.req.initial_pose.position.x = float(x)
        self.req.initial_pose.position.y = float(y)
        self.req.initial_pose.position.z = 0.1

        self.req.initial_pose.orientation.w = math.cos(yaw / 2.0)
        self.req.initial_pose.orientation.x = 0.0
        self.req.initial_pose.orientation.y = 0.0
        self.req.initial_pose.orientation.z = math.sin(yaw / 2.0)

        self.get_logger().info(f'Спавн {model_name} в ({x:.2f}, {y:.2f}), yaw {yaw:.2f}')

        self.future = self.cli.call_async(self.req)
        rclpy.spin_until_future_complete(self, self.future)

        if self.future.result() is not None:
            self.get_logger().info(f'Успешный спавн {model_name}')
        else:
            self.get_logger().info(f'Ошибка при спавне {model_name}')

        time.sleep(0.15)

def main(args=None):
    rclpy.init(args=args)
    node = RandomSpawner()
    models = ['traffic_cone',
              'barrel_blue',
              'barrel_red',
              'barrel_yellow',
              'barrel_rolling_blue',
              'barrel_rolling_red',
              'barrel_rolling_yellow',
              'barrier_gate',
              'barrier_tape_row',
              'basalt_columns_1',
              'basalt_columns_2',
              'basalt_columns_3',
              'basalt_columns_4',
              'basalt_column_single',
              'cable_spool_lying',
              'cable_spool_standing',
              'cave_boulder_1',
              'cave_boulder_2',
              'cave_boulder_3',
              'container_blue',
              'container_red',
              'crate_large',
              'crate_medium',
              'crate_small',
              'crystal_cluster_1',
              'crystal_cluster_2',
              'crystal_cluster_5',
              'crystal_cluster_6',
              'crystal_spray_1',
              'delineator_post_orange',
              'delineator_post_white',
              'gravel_pile_c',
              'gravel_pile_granular_m_static',
              'gravel_pile_granular_square_mixed_static',
              'gravel_pile_granular_square_m_static',
              'gravel_pile_granular_square_s_static',
              'gravel_pile_granular_terrace_m_static',
              'gravel_pile_granular_terrace_s_static',
              'material_pile_large_a',
              'pipe_bundle_pyramid',
              'pipe_bundle_row',
              'plastic_barrier_red',
              'plastic_barrier_white',
              'road_barricade_striped',
              'road_barrier',
              'rock_cluster_1',
              'rock_cluster_2',
              'rock_cluster_3',
              'rock_large_1',
              'rock_large_2',
              'rock_medium_1',
              'rock_medium_2',
              'rock_small_1',
              'rock_small_2',
              'sand_pile_a',
              'sand_pile_granular_m_static',
              'sand_pile_granular_square_flat_static',
              'sand_pile_granular_square_mixed_static',
              'sand_pile_granular_square_m_static',
              'sand_pile_granular_square_s_static',
              'sand_pile_granular_terrace_m_static',
              'sand_pile_granular_terrace_s_static',
              'scaffold_bay_1lift',
              'scaffold_bay_2lift',
              'scaffold_tube_bundle',
              'scaffold_wall_3bays',
              'sign_go_straight',
              'sign_no_entry',
              'sign_obstacle_ahead',
              'sign_parking',
              'sign_road_narrows',
              'sign_road_works',
              'sign_road_works_mirrored',
              'sign_rockfall',
              'sign_slippery',
              'sign_speed_limit_10',
              'sign_speed_limit_5',
              'sign_stop',
              'sign_turn_left',
              'sign_turn_right',
              'sign_uneven_road',
              'sign_winding_road',
              'sign_yield',
              'soil_pile_granular_m_static',
              'soil_pile_granular_square_flat_static',
              'soil_pile_granular_square_mixed_static',
              'soil_pile_granular_square_m_static',
              'soil_pile_granular_square_s_static',
              'soil_pile_granular_terrace_m_static',
              'soil_pile_granular_terrace_s_static',
              'stalactite_1',
              'stalactite_2',
              'stalactite_3',
              'stalagmite_1',
              'stalagmite_2',
              'stalagmite_3',
              'stalagmite_4',
              'stalagmite_5',
              'stalagmite_6',
              'stalagnate_1',
              'stalagnate_2',
              'stalagnate_3',
              'steel_beams_2',
              'steel_beams_stack_6',
              'temporary_fence_1',
              'temporary_fence_3',
              'tire_single',
              'tire_stack_3',
              'wood_beams_stack',
              'wood_logs_pyramid'
            ]

    num_models = 20

    node.get_logger().info(f'Случайный спавн объектов в количестве: {num_models}') 

    for i in range(num_models):
        model = random.choice(models)
        x = random.uniform(-49,49)
        y = random.uniform(-37,37)

        yaw = random.uniform(-math.pi, math.pi)

        node.spawn_model(model, x, y, yaw, i)

    node.get_logger().info('спавн завершен')
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
