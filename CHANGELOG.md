# Changelog

## [0.2.0-alpha.1]

### Added

- Add the `cruzry1.geometry` package, exporting 13 named robot coordinate-frame identifiers as stable `FrameId` string constants with documented parent relationships.
- Add `JOINT_GROUP_TORSO` (`'torso'`) and extend `joint_ids_for_group` so the torso group resolves to the `[JOINT_TORSO_LIFT]` list as the success value of the returned `Result[list[str], RuntimeFailure]` (accessed via `.value`); unknown groups produce a `Failure` with `INVALID_ARGUMENT`.
- Add async `stop_controlled()` for an immediate Level-2 controlled stop and `query_descriptor()` for static joint-group descriptor and limit retrieval on the joint group controller.

### Changed

- **Breaking:** Rename side-specific joint constants from `JOINT_L_*`/`JOINT_R_*` to `JOINT_LEFT_*`/`JOINT_RIGHT_*` and change their string identifiers from `joint-l-*`/`joint-r-*` to `joint-left-*`/`joint-right-*`, including `joint-l-elbow-roll` to `joint-left-elbow-roll` and `joint-r-elbow-roll` to `joint-right-elbow-roll`. Update imports, stored identifiers and literal strings to the new names.
- **Breaking:** Migrate the joint group controller to the ROSA v0.2 contract: `enable`, `disable` and `set_targets` return `None` and raise `CallError`/`ErrorInfo` instead of returning `Result`; `name` becomes `group_id`; `observe_statuses`/`observe_states` are replaced by the `states` `StateView` property; target validation is mode-aware; and `set_targets` accepts only positive `watchdog_timeout` values.
- Re-type hardware identifier constants for joints, joint groups, cameras, IMU and 2D LiDAR from `str` to ROSA v0.2 identifier aliases (`JointId`, `JointGroupId`, `CameraId`, `ImuId`, `Lidar2DId`). These are aliases of `str` and do not change runtime behavior; the `joint_ids` property is now annotated `list[JointId]`.
- **Breaking:** Move the package dependency to ROSA v0.2.0-alpha.1 and bump the package version to 0.2.0a1. The exact pins `grpcio==1.59.0` and `protobuf==4.25.8` are removed, so applications requiring those versions must pin them directly; this does not remove the transitive dependencies.

## [0.1.0-alpha.1]

### Added

- Add `cruzry1.hardware.joint_groups` with left/right/dual-arm joint-group controllers, `joint_ids_for_group()`, `make_joint_group_controller()`, and `add_joint_group_entity_binding()` for validated joint state/status access, enable/disable, and target setting.
- Add generated hardware identifier constants for cameras, IMU, joints, 2D lidar, and lights, exposed through lazy `cruzry1.hardware` re-exports.
- Add the `cruzry1` package marker and PEP 561 `py.typed` markers for inline typing.
- Add `pyproject.toml` and `environment.yml` packaging for Python >=3.12 with `rosa` SDK `v0.1.0-alpha.1`, `grpcio==1.59.0`, and `protobuf==4.25.8` dependencies.
