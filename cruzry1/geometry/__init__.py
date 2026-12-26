from importlib import import_module
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from .frame import FRAME_BASE_LINK as FRAME_BASE_LINK
    from .frame import FRAME_CHASSIS_FRONT_IMU as FRAME_CHASSIS_FRONT_IMU
    from .frame import FRAME_CHASSIS_FRONT_LIDAR as FRAME_CHASSIS_FRONT_LIDAR
    from .frame import FRAME_CHASSIS_FRONT_STEREO_LEFT as FRAME_CHASSIS_FRONT_STEREO_LEFT
    from .frame import FRAME_CHASSIS_FRONT_STEREO_RIGHT as FRAME_CHASSIS_FRONT_STEREO_RIGHT
    from .frame import FRAME_CHASSIS_REAR_STEREO_LEFT as FRAME_CHASSIS_REAR_STEREO_LEFT
    from .frame import FRAME_CHASSIS_REAR_STEREO_RIGHT as FRAME_CHASSIS_REAR_STEREO_RIGHT
    from .frame import FRAME_HEAD_RGBD_OPTICAL as FRAME_HEAD_RGBD_OPTICAL
    from .frame import FRAME_LEFT_WRIST_PITCH_LINK as FRAME_LEFT_WRIST_PITCH_LINK
    from .frame import FRAME_LEFT_WRIST_RGBD_OPTICAL as FRAME_LEFT_WRIST_RGBD_OPTICAL
    from .frame import FRAME_PRISMATIC_LINK as FRAME_PRISMATIC_LINK
    from .frame import FRAME_RIGHT_WRIST_PITCH_LINK as FRAME_RIGHT_WRIST_PITCH_LINK
    from .frame import FRAME_RIGHT_WRIST_RGBD_OPTICAL as FRAME_RIGHT_WRIST_RGBD_OPTICAL

_EXPORTS = {
    "FRAME_BASE_LINK": ".frame",
    "FRAME_CHASSIS_FRONT_IMU": ".frame",
    "FRAME_CHASSIS_FRONT_LIDAR": ".frame",
    "FRAME_CHASSIS_FRONT_STEREO_LEFT": ".frame",
    "FRAME_CHASSIS_FRONT_STEREO_RIGHT": ".frame",
    "FRAME_CHASSIS_REAR_STEREO_LEFT": ".frame",
    "FRAME_CHASSIS_REAR_STEREO_RIGHT": ".frame",
    "FRAME_HEAD_RGBD_OPTICAL": ".frame",
    "FRAME_LEFT_WRIST_PITCH_LINK": ".frame",
    "FRAME_LEFT_WRIST_RGBD_OPTICAL": ".frame",
    "FRAME_PRISMATIC_LINK": ".frame",
    "FRAME_RIGHT_WRIST_PITCH_LINK": ".frame",
    "FRAME_RIGHT_WRIST_RGBD_OPTICAL": ".frame",
}
__all__ = list(_EXPORTS)


def __getattr__(name: str) -> Any:
    if name not in _EXPORTS:
        raise AttributeError(name)
    value = getattr(import_module(_EXPORTS[name], __name__), name)
    globals()[name] = value
    return value
