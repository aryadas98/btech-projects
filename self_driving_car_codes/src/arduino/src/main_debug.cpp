/*
#include <Arduino.h>

const int steer_dir_pin = 2;
const int steer_pwm_pin = 3;
const int rear_dir_pin = 4;
const int rear_pwm_pin = 5;

const bool rear_invert = 0;
const bool steer_invert = 0;

int16_t speed;
int16_t steering;

unsigned char rear_pwm;
bool rear_dir;
unsigned char steer_pwm;
bool steer_dir;

char output[30];

void apply_to_motors() {
    // put speed and steer in range
    speed = speed>255?255:speed;
    speed = speed<-255?-255:speed;

    steering = steering>255?255:steering;
    steering = steering<-255?-255:steering;

    // update log
    //info_msg.speed = speed;
    //info_msg.steering = steering;

    // set pwms
    rear_pwm = (unsigned char)abs(speed);
    steer_pwm = (unsigned char)abs(steering);

    // set dirs
    rear_dir = speed>=0;
    steer_dir = steering>=0;

    rear_dir = rear_invert?(1-rear_dir):rear_dir;
    steer_dir = steer_invert?(1-steer_dir):steer_dir;

    //sprintf(output,"%d %d %d %d",rear_dir,rear_pwm,steer_dir,steer_pwm);
    //Serial.println(output);
    
    // apply to motors
    digitalWrite(rear_dir_pin,rear_dir);
    analogWrite(rear_pwm_pin,rear_pwm);

    digitalWrite(steer_dir_pin,steer_dir);
    analogWrite(steer_pwm_pin,steer_pwm);
}

void setup() {
    pinMode(rear_pwm_pin,OUTPUT);
    pinMode(rear_dir_pin,OUTPUT);
    pinMode(steer_pwm_pin,OUTPUT);
    pinMode(steer_dir_pin,OUTPUT);

    steering = 0;
    speed = 0;

    //Serial.begin(9600);
    apply_to_motors();    
}

void loop() {

}
*/