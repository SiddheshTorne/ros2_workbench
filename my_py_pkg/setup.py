from setuptools import find_packages, setup

package_name = 'my_py_pkg'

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
    maintainer='siddhesh',
    maintainer_email='siddhesh@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            "robot_news_station = my_py_pkg.robot_news_station:main",
            "robot_news_subcriber = my_py_pkg.robot_news_subcriber:main",
            "number_publisher = my_py_pkg.number_publisher:main",
            "number_counter = my_py_pkg.number_counter:main",
            "add_two_ints_server = my_py_pkg.add_two_ints_server:main",
            "add_two_ints_client_no_oop = my_py_pkg.add_two_ints_client_no_oop:main",
            "add_two_ints_client = my_py_pkg.add_two_ints_client:main",
            "hardware_status_publisher = my_py_pkg.hardware_status_publisher:main",
            "compute_rectangle_area = my_py_pkg.compute_rectangle_area:main",
            "compute_rectangle_area_client = my_py_pkg.compute_rectangle_area_client:main",
            "led_panel = my_py_pkg.led_panel:main",
            "battery = my_py_pkg.battery:main",
            "turtle_spawner_remover = my_py_pkg.turtle_spawner_remover:main",
            "turtle_chase_movement = my_py_pkg.turtle_chase_movement:main"
        ],
    },
)
