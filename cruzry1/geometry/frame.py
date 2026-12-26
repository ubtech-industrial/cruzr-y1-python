# Hand-authored product frame constants (to be synced back to upstream ts2x/domain-model).

from __future__ import annotations

from typing import TYPE_CHECKING, Final

if TYPE_CHECKING:
    from rosa.spatial.geometry import FrameId

#: Chassis base reference frame (navigation-board).
FRAME_BASE_LINK: Final[FrameId] = "base_link"
#: Torso lift platform reference frame (motion-board).
FRAME_PRISMATIC_LINK: Final[FrameId] = "prismatic_link"
#: Left arm wrist pitch link reference frame (motion-board).
FRAME_LEFT_WRIST_PITCH_LINK: Final[FrameId] = "L_wrist_pitch_link"
#: Right arm wrist pitch link reference frame (motion-board).
FRAME_RIGHT_WRIST_PITCH_LINK: Final[FrameId] = "R_wrist_pitch_link"

#: Head RGB-D color optical frame (parent: prismatic_link, source: arm-kinematics).
FRAME_HEAD_RGBD_OPTICAL: Final[FrameId] = "middle_camera_color_optical_frame"
#: Left wrist RGB-D color optical frame (parent: L_wrist_pitch_link, source: arm-kinematics).
FRAME_LEFT_WRIST_RGBD_OPTICAL: Final[FrameId] = "left_camera_color_optical_frame"
#: Right wrist RGB-D color optical frame (parent: R_wrist_pitch_link, source: arm-kinematics).
FRAME_RIGHT_WRIST_RGBD_OPTICAL: Final[FrameId] = "right_camera_color_optical_frame"

#: Chassis front stereo left (Camera1) optical frame (parent: base_link).
FRAME_CHASSIS_FRONT_STEREO_LEFT: Final[FrameId] = "chassis_front_stereo_left_optical_frame"
#: Chassis front stereo right (Camera2) optical frame (parent: chassis_front_stereo_left_optical_frame).
FRAME_CHASSIS_FRONT_STEREO_RIGHT: Final[FrameId] = "chassis_front_stereo_right_optical_frame"
#: Chassis front stereo-coupled IMU frame (parent: chassis_front_stereo_left_optical_frame).
FRAME_CHASSIS_FRONT_IMU: Final[FrameId] = "chassis_front_imu_frame"
#: Chassis rear stereo left (Camera1) optical frame (parent: base_link).
FRAME_CHASSIS_REAR_STEREO_LEFT: Final[FrameId] = "chassis_rear_stereo_left_optical_frame"
#: Chassis rear stereo right (Camera2) optical frame (parent: chassis_rear_stereo_left_optical_frame).
FRAME_CHASSIS_REAR_STEREO_RIGHT: Final[FrameId] = "chassis_rear_stereo_right_optical_frame"
#: Chassis front 2D lidar sensor frame (parent: base_link).
FRAME_CHASSIS_FRONT_LIDAR: Final[FrameId] = "chassis_front_lidar_frame"
