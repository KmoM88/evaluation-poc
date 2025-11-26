import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch.substitutions import TextSubstitution

def generate_launch_description():
    
    pkg_ros_gz_sim_share = get_package_share_directory('ros_gz_sim')
    
    world_name_arg = DeclareLaunchArgument(
        'world', 
        default_value='empty.sdf', 
        description='Nombre del archivo de mundo Gazebo a lanzar'
    )
    
    gz_args_with_headless = [
        LaunchConfiguration('world'), 
        TextSubstitution(text=' '),
        TextSubstitution(text='-s')
    ]

    gz_sim_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_ros_gz_sim_share, 'launch', 'gz_sim.launch.py')
        ),
        launch_arguments={
            'gz_args': gz_args_with_headless,
        }.items()
    )

    return LaunchDescription([
        world_name_arg,
        gz_sim_launch
    ])