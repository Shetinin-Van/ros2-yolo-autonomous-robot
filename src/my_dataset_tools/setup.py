from setuptools import find_packages, setup

package_name = 'my_dataset_tools'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='van',
    maintainer_email='jabkenj@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'random_spawner = my_dataset_tools.random_spawner:main',
            'camera_viewer = my_dataset_tools.camera_viewer:main',
        ],
    },
)
