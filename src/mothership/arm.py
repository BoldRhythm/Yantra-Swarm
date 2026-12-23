import os

os.environ["MAVLINK20"] = "1"

from pymavlink import mavutil
from pymavlink.dialects.v20 import common as mavlink2
import time
import serial


def arm(connection):
    connection.mav.command_long_send(
        connection.target_system,
        connection.target_component,
        mavutil.mavlink.MAV_CMD_COMPONENT_ARM_DISARM,
        0,    # Confirmation
        1,    # Param 1: Arm = 1, Disarm = 0
        21196,    # Param 2
        0,    # Param 3
        0,    # Param 4
        0,    # Param 5
        0,    # Param 6
        0     # Param 7
    )

def acknowledge(connection):
    ack = connection.recv_match(
        type='COMMAND_ACK',
        blocking=True,
        timeout=5
    )

    if ack:
        print(ack)
    else:
        print("No acknowledgement received")


def main():
    print("Pymavlink ON")

    the_connection = mavutil.mavlink_connection('/dev/ttyACM1', baud=115200)

    # Wait for first heartbeat
    the_connection.wait_heartbeat()

    print("Heartbeat from system (system %u component %u)" % (the_connection.target_system, the_connection.target_component))
    print("MAVLink version:", mavutil.mavlink.WIRE_PROTOCOL_VERSION)
    print("MAVLink 2 enabled:", the_connection.mavlink20())

    # Arm
    arm(the_connection)
    # Acknowledge
    acknowledge(the_connection)



if __name__ == '__main__':
    main()
