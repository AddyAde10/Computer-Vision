

import numpy as np
from ctypes import * # convert float to uint32
from sensor_msgs.msg import PointCloud2
import rospy

pub = None

def callback(data):
    # here is the callback for the listener
    pass

    # edit the incoming data

    # we need to publish the modified pointcloud 


def filter():

    # initialize filter node
    rospy.init_node('filter')

    # subscribe to pointcloud and publish filtered pointcloud
    rospy.Subscriber("/cloud_map", PointCloud2, callback)

    rospy.spin()

if __name__ == '__main__':
    filter()
