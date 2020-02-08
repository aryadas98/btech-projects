#!/bin/bash
set -e

rm -rf ./src/arduino/lib/ros_lib
cd ../../ && catkin_make && cd ./src/car_arduino/
rosrun rosserial_arduino make_libraries.py ./src/arduino/lib/
source ../../devel/setup.bash