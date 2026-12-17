from setuptools import find_packages, setup

package_name = 'robot_python_examples'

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
    maintainer='santosh',
    maintainer_email='chandisantoshkumargoud@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'hello_robot = robot_python_examples.hello_robot:main',
            'hello_robot_subscriber = robot_python_examples.hello_robot_subscriber:main',
        ],
    },
)
