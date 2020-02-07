#ifndef _ROS_car_arduino_car_info_h
#define _ROS_car_arduino_car_info_h

#include <stdint.h>
#include <string.h>
#include <stdlib.h>
#include "ros/msg.h"

namespace car_arduino
{

  class car_info : public ros::Msg
  {
    public:
      typedef int16_t _speed_type;
      _speed_type speed;
      typedef int16_t _steering_type;
      _steering_type steering;

    car_info():
      speed(0),
      steering(0)
    {
    }

    virtual int serialize(unsigned char *outbuffer) const
    {
      int offset = 0;
      union {
        int16_t real;
        uint16_t base;
      } u_speed;
      u_speed.real = this->speed;
      *(outbuffer + offset + 0) = (u_speed.base >> (8 * 0)) & 0xFF;
      *(outbuffer + offset + 1) = (u_speed.base >> (8 * 1)) & 0xFF;
      offset += sizeof(this->speed);
      union {
        int16_t real;
        uint16_t base;
      } u_steering;
      u_steering.real = this->steering;
      *(outbuffer + offset + 0) = (u_steering.base >> (8 * 0)) & 0xFF;
      *(outbuffer + offset + 1) = (u_steering.base >> (8 * 1)) & 0xFF;
      offset += sizeof(this->steering);
      return offset;
    }

    virtual int deserialize(unsigned char *inbuffer)
    {
      int offset = 0;
      union {
        int16_t real;
        uint16_t base;
      } u_speed;
      u_speed.base = 0;
      u_speed.base |= ((uint16_t) (*(inbuffer + offset + 0))) << (8 * 0);
      u_speed.base |= ((uint16_t) (*(inbuffer + offset + 1))) << (8 * 1);
      this->speed = u_speed.real;
      offset += sizeof(this->speed);
      union {
        int16_t real;
        uint16_t base;
      } u_steering;
      u_steering.base = 0;
      u_steering.base |= ((uint16_t) (*(inbuffer + offset + 0))) << (8 * 0);
      u_steering.base |= ((uint16_t) (*(inbuffer + offset + 1))) << (8 * 1);
      this->steering = u_steering.real;
      offset += sizeof(this->steering);
     return offset;
    }

    const char * getType(){ return "car_arduino/car_info"; };
    const char * getMD5(){ return "6686e1c91e4d8c6b1b8bd6dea5fe1408"; };

  };

}
#endif