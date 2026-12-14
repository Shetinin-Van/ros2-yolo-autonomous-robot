import os

import re

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import (
    IncludeLaunchDescription,
    AppendEnvironmentVariable,
    DeclareLaunchArgument,
    OpaqueFunction
)
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from launch.substitutions import LaunchConfiguration
import xacro

def generate_launch_description():

    camera_pitch = DeclareLaunchArgument('camera_pitch', default_value='0.2')


    def launch_setup(context, *args, **kwargs):
        gazebo_ros_dir = get_package_share_directory('gazebo_ros')
        pkg_simulation = get_package_share_directory('loader_simulation')
        pkg_description = get_package_share_directory('loader_description')

        world = os.path.join(pkg_simulation, 'worlds', 'empty_world.sdf')
        camera_pitch_val = LaunchConfiguration('camera_pitch').perform(context)

        xacro_file = os.path.join(pkg_description, 'urdf', 'wheel_loader.urdf.xacro')
        doc = xacro.process_file(xacro_file, mappings={'sim': 'classic', 'camera_pitch': camera_pitch_val})
        robot_desc = doc.toxml()
        robot_desc = re.sub(r'<\?xml.*?\?>', '', robot_desc)
        robot_desc = re.sub(r'<!--.*?-->', '', robot_desc)
        robot_desc = re.sub(r'\s+', ' ', robot_desc).strip()

        gazebo_model_path = AppendEnvironmentVariable(
            name='GAZEBO_MODEL_PATH',
            value=os.path.join(pkg_simulation, 'models') + ':' + os.path.join(pkg_description, '..')
        )

        gazebo_resource_path = AppendEnvironmentVariable(
            name='GAZEBO_RESOURCE_PATH',
            value='/usr/share/gazebo-11'
        )

        gzserver = IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(gazebo_ros_dir, 'launch', 'gzserver.launch.py')
            ),
            launch_arguments={'world': world}.items()
        )

        gzclient = IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(gazebo_ros_dir, 'launch', 'gzclient.launch.py')
            )
        )

        robot_state_publisher = Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{'robot_description': robot_desc, 'use_sim_time': True}],
            output='screen'
        )

        spawn_entity = Node(
            package='gazebo_ros',
            executable='spawn_entity.py',
            arguments=['-topic', 'robot_description', '-entity', 'my_loader', '-z', '1.0'],
            output='screen'
        )

        spawn_joint_state_broadcaster = Node(
            package='controller_manager',
            executable='spawner',
            arguments=['joint_state_broadcaster'],
            output='screen'
        )

        spawn_diff_drive_controller = Node(
            package='controller_manager',
            executable='spawner',
            arguments=['diff_drive_controller'],
            remappings=[('/diff_drive_controller/cmd_vel', '/cmd_vel')],
            output='screen'
        )
        joy_node = Node(
            package='joy_linux',
            executable='joy_linux_node',
            parameters=[{'dev': '/dev/input/js0', 'deadzone': 0.05}],
            output='screen'
        )
        
        teleop_node = Node(
            package='teleop_twist_joy',
            executable='teleop_node',
            name='teleop_twist_joy',
            parameters=[os.path.join(pkg_simulation, 'config', 'joy_config.yaml')],
            remappings=[('cmd_vel', 'diff_drive_controller/cmd_vel_unstamped')],
            output='screen'
        )
    
    
        return [
            gazebo_model_path,
            gazebo_resource_path,
            gzserver,
            gzclient,
            robot_state_publisher,
            spawn_entity,
            spawn_joint_state_broadcaster,
            spawn_diff_drive_controller,
            joy_node,
            teleop_node
        ]
    return LaunchDescription([camera_pitch, OpaqueFunction(function=launch_setup)])
