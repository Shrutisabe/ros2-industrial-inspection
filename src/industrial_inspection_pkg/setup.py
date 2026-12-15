from setuptools import find_packages, setup

package_name = 'industrial_inspection_pkg'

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
    maintainer='dell',
    maintainer_email='shrutisabe@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'camera_publisher = industrial_inspection_pkg.camera_publisher:main',
            'image_processing = industrial_inspection_pkg.image_processing:main',
            'defect_detection = industrial_inspection_pkg.defect_detection:main',
            'quality_decision = industrial_inspection_pkg.quality_decision:main',
        ],
    },
)
