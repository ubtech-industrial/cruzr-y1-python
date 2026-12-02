# Changelog

## [0.1.0-alpha.1]

### Added

- Add `cruzry1.hardware.joint_groups` with left/right/dual-arm joint-group controllers, `joint_ids_for_group()`, `make_joint_group_controller()`, and `add_joint_group_entity_binding()` for validated joint state/status access, enable/disable, and target setting.
- Add generated hardware identifier constants for cameras, IMU, joints, 2D lidar, and lights, exposed through lazy `cruzry1.hardware` re-exports.
- Add the `cruzry1` package marker and PEP 561 `py.typed` markers for inline typing.
- Add `pyproject.toml` and `environment.yml` packaging for Python >=3.12 with `rosa` SDK `v0.1.0-alpha.1`, `grpcio==1.59.0`, and `protobuf==4.25.8` dependencies.
