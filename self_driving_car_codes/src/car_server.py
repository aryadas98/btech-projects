#!/usr/bin/python
import rospy
from std_msgs.msg import Empty,Int16,Bool

class CarServer():

    def __init__(self):
        rospy.init_node('car_server')

        self.connected = False
        self.last_recv = rospy.Time.now()
        self.connected_timeout = rospy.Duration.from_sec(0.5) # 200 ms

        self.car_server_pub = rospy.Publisher("/car/ping",Empty,queue_size=10,latch=False)
        self.car_connected_pub = rospy.Publisher("/car/connected",Bool,queue_size=10,latch=False)
        rospy.Subscriber("/car/speed",Int16,self.speed_callback)
        rospy.Subscriber("/car/steering",Int16,self.steering_callback)

        self.rate = rospy.Rate(5) # 5 Hz

    def speed_callback(self,msg):
        self.last_recv = rospy.Time.now()

    def steering_callback(self,msg):
        self.last_recv = rospy.Time.now()
    
    def spin(self):
        while not rospy.is_shutdown():
            if (rospy.Time.now() - self.last_recv >= self.connected_timeout):
                self.connected = False
            else:
                self.connected = True
            
            #print(rospy.Time.now() - self.last_recv)

            self.car_server_pub.publish()
            self.car_connected_pub.publish(self.connected)
            self.rate.sleep()

if __name__ == "__main__":
    server = CarServer()
    server.spin()