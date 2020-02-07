#!/bin/bash
rm -rf arduino-src/lib/ros_lib
cd ../../ && catkin_make install && cd src/car_arduino
rosrun rosserial_arduino make_libraries.py arduino-src/lib/
source ../../devel/setup.bash