"""Cruzr Y1 joint group controllers and entity bindings."""

from __future__ import annotations

from typing import Any

from rosa import CallError, Duration, ErrorInfo, StateView
from rosa.hardware.joint import (
    JointControlError,
    JointControlMode,
    JointControlService,
    JointGroupController,
    JointGroupDescriptor,
    JointGroupId,
    JointId,
    JointStatesSnapshot,
    JointTarget,
)
from rosa.remote import TransportError
from rosa.runtime import Failure, Result, RuntimeFailure
from rosa.runtime.bindings import (
    BindingCatalog,
    BindingFailure,
    EntityBinding,
    ServiceSelector,
)

from .joint import (
    JOINT_GROUP_DUAL_ARMS,
    JOINT_GROUP_LEFT_ARM,
    JOINT_GROUP_RIGHT_ARM,
    JOINT_GROUP_TORSO,
    JOINT_LEFT_ELBOW_ROLL,
    JOINT_LEFT_ELBOW_YAW,
    JOINT_LEFT_SHOULDER_PITCH,
    JOINT_LEFT_SHOULDER_ROLL,
    JOINT_LEFT_SHOULDER_YAW,
    JOINT_LEFT_WRIST_PITCH,
    JOINT_LEFT_WRIST_ROLL,
    JOINT_RIGHT_ELBOW_ROLL,
    JOINT_RIGHT_ELBOW_YAW,
    JOINT_RIGHT_SHOULDER_PITCH,
    JOINT_RIGHT_SHOULDER_ROLL,
    JOINT_RIGHT_SHOULDER_YAW,
    JOINT_RIGHT_WRIST_PITCH,
    JOINT_RIGHT_WRIST_ROLL,
    JOINT_TORSO_LIFT,
)

_LEFT_ARM_JOINT_IDS = (
    JOINT_LEFT_SHOULDER_PITCH,
    JOINT_LEFT_SHOULDER_ROLL,
    JOINT_LEFT_SHOULDER_YAW,
    JOINT_LEFT_ELBOW_ROLL,
    JOINT_LEFT_ELBOW_YAW,
    JOINT_LEFT_WRIST_ROLL,
    JOINT_LEFT_WRIST_PITCH,
)

_RIGHT_ARM_JOINT_IDS = (
    JOINT_RIGHT_SHOULDER_PITCH,
    JOINT_RIGHT_SHOULDER_ROLL,
    JOINT_RIGHT_SHOULDER_YAW,
    JOINT_RIGHT_ELBOW_ROLL,
    JOINT_RIGHT_ELBOW_YAW,
    JOINT_RIGHT_WRIST_ROLL,
    JOINT_RIGHT_WRIST_PITCH,
)

_TORSO_JOINT_IDS = (JOINT_TORSO_LIFT,)


def joint_ids_for_group(group_id: str) -> Result[list[str], RuntimeFailure]:
    """Return the ordered joints for a supported group, or an error result."""
    if group_id == JOINT_GROUP_LEFT_ARM:
        return Result(value=list(_LEFT_ARM_JOINT_IDS))
    if group_id == JOINT_GROUP_RIGHT_ARM:
        return Result(value=list(_RIGHT_ARM_JOINT_IDS))
    if group_id == JOINT_GROUP_DUAL_ARMS:
        return Result(value=[*_LEFT_ARM_JOINT_IDS, *_RIGHT_ARM_JOINT_IDS])
    if group_id == JOINT_GROUP_TORSO:
        return Result(value=list(_TORSO_JOINT_IDS))
    return Result(
        error=Failure(
            RuntimeFailure.INVALID_ARGUMENT,
            int(RuntimeFailure.INVALID_ARGUMENT),
            f"unknown joint group: {group_id}",
        )
    )


def _is_valid_target(target: JointTarget) -> bool:
    if target.mode is JointControlMode.position:
        return target.position is not None
    if target.mode is JointControlMode.velocity:
        return target.velocity is not None and target.position is None
    if target.mode is JointControlMode.effort:
        return target.effort is not None and target.position is None and target.velocity is None
    return False


class _JointGroupControllerEntity:
    """Internal adapter for one named Cruzr Y1 joint group."""

    def __init__(
        self,
        service: JointControlService,
        group_id: JointGroupId,
        joint_ids: list[JointId],
    ) -> None:
        self._service = service
        self._group_id = group_id
        self._joint_ids = tuple(joint_ids)

    @property
    def group_id(self) -> JointGroupId:
        """Return the logical group identifier."""
        return self._group_id

    @property
    def joint_ids(self) -> list[JointId]:
        """Return the ordered joint identifiers belonging to this group."""
        return list(self._joint_ids)

    @property
    def states(self) -> StateView[JointStatesSnapshot, JointControlError | TransportError]:
        """Observe combined drive status and measured motion states for this group."""
        return self._service.observe_joint_states(self.joint_ids)

    async def query_descriptor(self) -> JointGroupDescriptor:
        """Query static descriptors and limits for this joint group."""
        descriptor = await self._service.query_group_descriptor(self._group_id)
        if descriptor is None:
            raise CallError(
                ErrorInfo(
                    JointControlError.group_not_found,
                    int(JointControlError.group_not_found),
                    f"unknown joint group: {self._group_id}",
                )
            )
        return descriptor

    async def enable(self) -> None:
        """Enable all joint drives in this group."""
        await self._service.enable(self.joint_ids)

    async def disable(self) -> None:
        """Disable all joint drives in this group."""
        await self._service.disable(self.joint_ids)

    async def stop_controlled(self) -> None:
        """Request an immediate Level-2 controlled stop across all joints in this group."""
        await self._service.stop_controlled(self.joint_ids)

    async def set_targets(
        self,
        targets: list[JointTarget],
        watchdog_timeout: Duration | None = None,
    ) -> None:
        """Validate and forward joint targets to the underlying service."""
        if not targets:
            return
        if watchdog_timeout is not None and watchdog_timeout <= Duration.ZERO:
            raise CallError(
                ErrorInfo(
                    JointControlError.invalid_watchdog_timeout,
                    int(JointControlError.invalid_watchdog_timeout),
                    "watchdog_timeout must be positive",
                )
            )
        seen: set[str] = set()
        for target in targets:
            if target.joint_id not in self._joint_ids:
                raise CallError(
                    ErrorInfo(
                        JointControlError.joint_not_found,
                        int(JointControlError.joint_not_found),
                        f"joint {target.joint_id!r} is not in group {self._group_id!r}",
                    )
                )
            if target.joint_id in seen or not _is_valid_target(target):
                raise CallError(
                    ErrorInfo(
                        JointControlError.invalid_target,
                        int(JointControlError.invalid_target),
                        "target joint ids must be unique and fields must match control mode",
                    )
                )
            seen.add(target.joint_id)
        await self._service.set_targets(targets, watchdog_timeout)


async def make_joint_group_controller(
    context: Any,
    entity_id: str,
    selector: ServiceSelector,
) -> Result[JointGroupController, Any]:
    """Build a group controller using the selected joint control service."""
    group = joint_ids_for_group(entity_id)
    if group.error is not None:
        return Result(error=group.error)
    if group.value is None:
        return Result(
            error=Failure(
                RuntimeFailure.INTERNAL,
                int(RuntimeFailure.INTERNAL),
                "joint group lookup returned neither a value nor an error",
            )
        )
    service = await context.get_system_service(JointControlService, selector)
    if service.error is not None:
        return Result(error=service.error)
    return _create_joint_group_controller(service.value, entity_id, group.value)


def _create_joint_group_controller(
    service: JointControlService | None,
    group_id: str,
    joint_ids: list[str],
) -> Result[JointGroupController, RuntimeFailure]:
    """Validate group data before constructing the internal entity adapter."""
    if (
        service is None
        or not group_id
        or not joint_ids
        or any(not joint_id for joint_id in joint_ids)
    ):
        return Result(
            error=Failure(
                RuntimeFailure.INVALID_ARGUMENT,
                int(RuntimeFailure.INVALID_ARGUMENT),
                "JointGroupControllerEntity needs a service, group_id and joints",
            )
        )
    if len(set(joint_ids)) != len(joint_ids):
        return Result(
            error=Failure(
                RuntimeFailure.INVALID_ARGUMENT,
                int(RuntimeFailure.INVALID_ARGUMENT),
                "joint ids must be unique",
            )
        )
    return Result(value=_JointGroupControllerEntity(service, group_id, joint_ids))


def add_joint_group_entity_binding(
    catalog: BindingCatalog,
) -> Result[None, BindingFailure]:
    """Register the Python equivalent of the Cruzr Y1 C++ entity factory."""
    return catalog.add_entity(
        EntityBinding(
            entity=JointGroupController,
            factory=make_joint_group_controller,
        )
    )


__all__ = [
    "add_joint_group_entity_binding",
    "joint_ids_for_group",
    "make_joint_group_controller",
]
