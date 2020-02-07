#include <Arduino.h>
#include <ros.h>
#include <car_arduino/car_speed.h>
#include <car_arduino/car_steering.h>
#include <car_arduino/car_info.h>
#include <std_msgs/Empty.h>

// constants

const unsigned long long int info_publish_delay = 300; // milliseconds
const unsigned long long int ping_timeout = 300; // milliseconds
const byte steer_dir_pin = 2;
const byte steer_pwm_pin = 3;
const byte rear_dir_pin = 4;
const byte rear_pwm_pin = 5;

const bool rear_invert = 0;
const bool steer_invert = 0;

// state variables

ros::NodeHandle nh;

int16_t speed;
int16_t steering;

car_arduino::car_info info_msg;

unsigned long long int last_pub;
unsigned long long int last_ping;

bool connected;

// motor variables
unsigned char rear_pwm;
bool rear_dir;
unsigned char steer_pwm;
bool steer_dir;

void apply_to_motors() {
    // put speed and steer in range
    speed = speed>255?255:speed;
    speed = speed<-255?-255:speed;

    steering = steering>255?255:steering;
    steering = steering<-255?-255:steering;

    // update log
    info_msg.speed = speed;
    info_msg.steering = steering;

    // set pwms
    rear_pwm = (unsigned char)abs(speed);
    steer_pwm = (unsigned char)abs(steering);

    // if arduino is not connected, abort
    if (!connected) {
        rear_pwm = 0;
        steer_pwm = 0;
    }

    // set dirs
    rear_dir = speed>=0;
    steer_dir = steering>=0;

    rear_dir = rear_invert?(1-rear_dir):rear_dir;
    steer_dir = steer_invert?(1-steer_dir):steer_dir;
    
    // apply to motors
    digitalWrite(rear_dir_pin,rear_dir);
    analogWrite(rear_pwm_pin,rear_pwm);

    digitalWrite(steer_dir_pin,steer_dir);
    analogWrite(steer_pwm_pin,steer_pwm);
}

void car_ping_handler(const std_msgs::Empty &msg) {
    last_ping = millis();
}

void set_speed(const car_arduino::car_speed &msg) {
    speed = msg.speed;
    apply_to_motors();
}

void set_steering(const car_arduino::car_steering &msg) {
    steering = msg.steering;
    apply_to_motors();
}

ros::Subscriber<car_arduino::car_speed> car_arduino_speed("car_arduino_speed", set_speed);
ros::Subscriber<car_arduino::car_steering> car_arduino_steering("car_arduino_steering", set_steering);
ros::Subscriber<std_msgs::Empty> car_arduino_ping("car_arduino_ping",car_ping_handler);
ros::Publisher car_arduino_info("car_arduino_info", &info_msg);

void setup() {
    // begin communication
    
    nh.initNode();
    nh.subscribe(car_arduino_speed);
    nh.subscribe(car_arduino_steering);
    nh.subscribe(car_arduino_ping);
    nh.advertise(car_arduino_info);

    pinMode(LED_BUILTIN,OUTPUT);
    last_ping = 0;
    connected = false;

    // setup motors

    pinMode(rear_pwm_pin,OUTPUT);
    pinMode(rear_dir_pin,OUTPUT);
    pinMode(steer_pwm_pin,OUTPUT);
    pinMode(steer_dir_pin,OUTPUT);
    
    speed = 0;
    steering = 0;

    apply_to_motors();

    car_arduino_info.publish(&info_msg);
    last_pub = millis();
}

void loop() {
    if (millis() - last_pub > info_publish_delay) {
        car_arduino_info.publish(&info_msg);
        last_pub = millis();
    }

    if (millis() - last_ping > ping_timeout && connected) {
        connected = false;
        apply_to_motors();
    } else if (millis() - last_ping <= ping_timeout && !connected) {
        connected = true;
        apply_to_motors();
    }

    digitalWrite(LED_BUILTIN,connected);
    
    nh.spinOnce();
    delay(1);
}