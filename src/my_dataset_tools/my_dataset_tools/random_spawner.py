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
        self.req.initial_pose.position.z = 0.05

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
    models = [
        'barrel_blue',
        'barrel_red',
        'barrel_rolling_blue',
        'barrel_rolling_red',
        'barrel_rolling_yellow',
        'barrel_yellow',
        'barrier_gate',
        'basalt_column_single',
        'basalt_columns_1',
        'basalt_columns_2',
        'basalt_columns_3',
        'basalt_columns_4',
        'cable_spool_standing',
        'cave_boulder_1',
        'cave_boulder_2',
        'cave_boulder_3',
        'container_blue',
        'container_red',
        'crate_large',
        'crate_medium',
        'crystal_cluster_1',
        'crystal_cluster_2',
        'crystal_cluster_3',
        'crystal_cluster_4',
        'crystal_cluster_5',
        'crystal_cluster_6',
        'crystal_spray_1',
        'crystal_spray_2',
        'delineator_post_orange',
        'delineator_post_white',
        'dump_hopper',
        'gravel_pile_flat_soct',
        'gravel_pile_flat_ssph',
        'gravel_pile_pyr_soct',
        'gravel_pile_pyr_ssph',
        'gravel_pile_round_soct',
        'gravel_pile_round_ssph',
        'gravel_pile_terr_soct',
        'gravel_pile_terr_ssph',
        'loading_sandbox_large',
        'loading_sandbox_medium',
        'loading_sandbox_small',
        'plastic_barrier_red',
        'plastic_barrier_white',
        'rock_cluster_1',
        'rock_cluster_2',
        'rock_cluster_3',
        'rock_large_1',
        'rock_large_2',
        'rock_medium_1',
        'sand_pile_flat_soct',
        'sand_pile_flat_ssph',
        'sand_pile_pyr_soct',
        'sand_pile_pyr_ssph',
        'sand_pile_round_soct',
        'sand_pile_round_ssph',
        'sand_pile_terr_soct',
        'sand_pile_terr_ssph',
        'scaffold_bay_1lift',
        'scaffold_tower_2lift',
        'sign_go_straight',
        'sign_no_entry',
        'sign_obstacle_ahead',
        'sign_parking',
        'sign_road_narrows',
        'sign_road_works',
        'sign_road_works_mirror',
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
        'slope_hill_10deg',
        'slope_side_8deg',
        'soil_pile_flat_soct',
        'soil_pile_flat_ssph',
        'soil_pile_pyr_soct',
        'soil_pile_pyr_ssph',
        'soil_pile_round_soct',
        'soil_pile_round_ssph',
        'soil_pile_terr_soct',
        'soil_pile_terr_ssph',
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
        'step_15cm',
        'step_70cm',
        'surface_compacted_soil',
        'surface_loose_sand',
        'surface_mud',
        'surface_wet_gravel',
        'temporary_fence_1',
        'tire_stack_3',
        'traffic_cone',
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
