from pymavlink import mavutil
from pymavlink.dialects.v20 import common as mavlink2
import time
import serial


def system_time_send(self, time_unix_usec, time_boot_ms, force_mavlink1=False):
    '''
    The system time is the time of the master clock, typically the
    computer clock of the main onboard computer.

    time_unix_usec    : Timestamp (UNIX epoch time). (uint64_t)
    time_boot_ms      : Timestamp (time since system boot). (uint32_t)
    '''
    return time_boot_ms
    

def main():
    print("Pymavlink ON")

    start_time = time.time()

    the_connection = mavutil.mavlink_connection('/dev/ttyACM0', baud=115200)

    # Wait for first heartbeat
    the_connection.wait_heartbeat()

    print("Heartbeat from system (system %u component %u)" % (the_connection.target_system, the_connection.target_component))

    msg = the_connection.recv_match(type="SYSTEM_TIME", blocking=True, timeout=5)

    # Calculate required timestamps as integers
    time_unix_usec = int(time.time() * 1e6)
    time_boot_ms = int((time.time() - start_time) * 1000)
    
    print(the_connection.mav.system_time_send(time_unix_usec, time_boot_ms))

    if msg:
        print(f"Received -> Unix: {msg.time_unix_usec}, Boot: {msg.time_boot_ms}")
    else:
        print("No SYSTEM_TIME message received (timed out).")
    


if __name__ == '__main__':
    main()
