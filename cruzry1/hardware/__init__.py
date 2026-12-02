# ts2x-generated package
from importlib import import_module
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from .camera import CAMERA_CHASSIS_FRONT_STEREO as CAMERA_CHASSIS_FRONT_STEREO
    from .camera import CAMERA_CHASSIS_LEFT_TOF as CAMERA_CHASSIS_LEFT_TOF
    from .camera import CAMERA_CHASSIS_REAR_STEREO as CAMERA_CHASSIS_REAR_STEREO
    from .camera import CAMERA_CHASSIS_RIGHT_TOF as CAMERA_CHASSIS_RIGHT_TOF
    from .camera import CAMERA_HEAD_RGBD as CAMERA_HEAD_RGBD
    from .camera import CAMERA_LEFT_ARM_RGBD as CAMERA_LEFT_ARM_RGBD
    from .camera import CAMERA_RIGHT_ARM_RGBD as CAMERA_RIGHT_ARM_RGBD
    from .imu import IMU_CHASSIS_FRONT as IMU_CHASSIS_FRONT
    from .joint import JOINT_GROUP_DUAL_ARMS as JOINT_GROUP_DUAL_ARMS
    from .joint import JOINT_GROUP_LEFT_ARM as JOINT_GROUP_LEFT_ARM
    from .joint import JOINT_GROUP_RIGHT_ARM as JOINT_GROUP_RIGHT_ARM
    from .joint import JOINT_L_ELBOW_ROLL as JOINT_L_ELBOW_ROLL
    from .joint import JOINT_L_ELBOW_YAW as JOINT_L_ELBOW_YAW
    from .joint import JOINT_L_SHOULDER_PITCH as JOINT_L_SHOULDER_PITCH
    from .joint import JOINT_L_SHOULDER_ROLL as JOINT_L_SHOULDER_ROLL
    from .joint import JOINT_L_SHOULDER_YAW as JOINT_L_SHOULDER_YAW
    from .joint import JOINT_L_WRIST_PITCH as JOINT_L_WRIST_PITCH
    from .joint import JOINT_L_WRIST_ROLL as JOINT_L_WRIST_ROLL
    from .joint import JOINT_R_ELBOW_ROLL as JOINT_R_ELBOW_ROLL
    from .joint import JOINT_R_ELBOW_YAW as JOINT_R_ELBOW_YAW
    from .joint import JOINT_R_SHOULDER_PITCH as JOINT_R_SHOULDER_PITCH
    from .joint import JOINT_R_SHOULDER_ROLL as JOINT_R_SHOULDER_ROLL
    from .joint import JOINT_R_SHOULDER_YAW as JOINT_R_SHOULDER_YAW
    from .joint import JOINT_R_WRIST_PITCH as JOINT_R_WRIST_PITCH
    from .joint import JOINT_R_WRIST_ROLL as JOINT_R_WRIST_ROLL
    from .joint import JOINT_TORSO_LIFT as JOINT_TORSO_LIFT
    from .lidar_2d import LIDAR_CHASSIS_FRONT as LIDAR_CHASSIS_FRONT
    from .light import LIGHT_CHASSIS_FRONT_LEFT as LIGHT_CHASSIS_FRONT_LEFT
    from .light import LIGHT_CHASSIS_FRONT_RIGHT as LIGHT_CHASSIS_FRONT_RIGHT
    from .light import LIGHT_CHASSIS_REAR_LEFT as LIGHT_CHASSIS_REAR_LEFT
    from .light import LIGHT_CHASSIS_REAR_RIGHT as LIGHT_CHASSIS_REAR_RIGHT
    from .light import LIGHT_GROUP_CHASSIS as LIGHT_GROUP_CHASSIS

_EXPORTS = {
    "CAMERA_CHASSIS_FRONT_STEREO": ".camera",
    "CAMERA_CHASSIS_LEFT_TOF": ".camera",
    "CAMERA_CHASSIS_REAR_STEREO": ".camera",
    "CAMERA_CHASSIS_RIGHT_TOF": ".camera",
    "CAMERA_HEAD_RGBD": ".camera",
    "CAMERA_LEFT_ARM_RGBD": ".camera",
    "CAMERA_RIGHT_ARM_RGBD": ".camera",
    "IMU_CHASSIS_FRONT": ".imu",
    "JOINT_GROUP_DUAL_ARMS": ".joint",
    "JOINT_GROUP_LEFT_ARM": ".joint",
    "JOINT_GROUP_RIGHT_ARM": ".joint",
    "JOINT_L_ELBOW_ROLL": ".joint",
    "JOINT_L_ELBOW_YAW": ".joint",
    "JOINT_L_SHOULDER_PITCH": ".joint",
    "JOINT_L_SHOULDER_ROLL": ".joint",
    "JOINT_L_SHOULDER_YAW": ".joint",
    "JOINT_L_WRIST_PITCH": ".joint",
    "JOINT_L_WRIST_ROLL": ".joint",
    "JOINT_R_ELBOW_ROLL": ".joint",
    "JOINT_R_ELBOW_YAW": ".joint",
    "JOINT_R_SHOULDER_PITCH": ".joint",
    "JOINT_R_SHOULDER_ROLL": ".joint",
    "JOINT_R_SHOULDER_YAW": ".joint",
    "JOINT_R_WRIST_PITCH": ".joint",
    "JOINT_R_WRIST_ROLL": ".joint",
    "JOINT_TORSO_LIFT": ".joint",
    "LIDAR_CHASSIS_FRONT": ".lidar_2d",
    "LIGHT_CHASSIS_FRONT_LEFT": ".light",
    "LIGHT_CHASSIS_FRONT_RIGHT": ".light",
    "LIGHT_CHASSIS_REAR_LEFT": ".light",
    "LIGHT_CHASSIS_REAR_RIGHT": ".light",
    "LIGHT_GROUP_CHASSIS": ".light",
}
__all__ = list(_EXPORTS)


def __getattr__(name: str) -> Any:
    if name not in _EXPORTS:
        raise AttributeError(name)
    value = getattr(import_module(_EXPORTS[name], __name__), name)
    globals()[name] = value
    return value
