import math

MODES = {"FIXED", "FIRST_PERSON", "THIRD_PERSON", "TRACK", "TOP", "FREE"}


def target_pose(mode, position, yaw=0, eye_height=1.62):
    if mode not in MODES:
        raise ValueError("CONFIG_INVALID")
    x,y,z = position
    if mode == "FIRST_PERSON":
        return dict(x=x,y=y+eye_height,z=z,yaw=yaw,pitch=0)
    if mode == "TOP":
        return dict(x=x,y=y+12,z=z,yaw=0,pitch=90)
    angle = math.radians(yaw)
    return dict(x=x+4*math.sin(angle), y=y+3, z=z-4*math.cos(angle),yaw=yaw,pitch=20)
