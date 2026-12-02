"""Cruzr Y1 joint group controllers and entity bindings."""

from __future__ import annotations

from typing import Any

from rosa import Failure, Result, StateView, TransportError
from rosa.hardware.joint import (
    EnableJointError,
    JointControlService,
    JointGroupController,
    JointStateGroup,
    JointStatusGroup,
    JointTarget,
    SetJointTargetError,
)
from rosa.runtime import RuntimeFailure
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
    JOINT_L_ELBOW_ROLL,
    JOINT_L_ELBOW_YAW,
    JOINT_L_SHOULDER_PITCH,
    JOINT_L_SHOULDER_ROLL,
    JOINT_L_SHOULDER_YAW,
    JOINT_L_WRIST_PITCH,
    JOINT_L_WRIST_ROLL,
    JOINT_R_ELBOW_ROLL,
    JOINT_R_ELBOW_YAW,
    JOINT_R_SHOULDER_PITCH,
    JOINT_R_SHOULDER_ROLL,
    JOINT_R_SHOULDER_YAW,
    JOINT_R_WRIST_PITCH,
    JOINT_R_WRIST_ROLL,
)

_LEFT_ARM_JOINT_IDS = (
    JOINT_L_SHOULDER_PITCH,
    JOINT_L_SHOULDER_ROLL,
    JOINT_L_SHOULDER_YAW,
    JOINT_L_ELBOW_ROLL,
    JOINT_L_ELBOW_YAW,
    JOINT_L_WRIST_ROLL,
    JOINT_L_WRIST_PITCH,
)

_RIGHT_ARM_JOINT_IDS = (
    JOINT_R_SHOULDER_PITCH,
    JOINT_R_SHOULDER_ROLL,
    JOINT_R_SHOULDER_YAW,
    JOINT_R_ELBOW_ROLL,
    JOINT_R_ELBOW_YAW,
    JOINT_R_WRIST_ROLL,
    JOINT_R_WRIST_PITCH,
)


def joint_ids_for_group(group_id: str) -> Result[list[str], RuntimeFailure]:
    """Return the ordered joints for a supported group, or an error result."""
    if group_id == JOINT_GROUP_LEFT_ARM:
        return Result(value=list(_LEFT_ARM_JOINT_IDS))
    if group_id == JOINT_GROUP_RIGHT_ARM:
        return Result(value=list(_RIGHT_ARM_JOINT_IDS))
    if group_id == JOINT_GROUP_DUAL_ARMS:
        return Result(value=[*_LEFT_ARM_JOINT_IDS, *_RIGHT_ARM_JOINT_IDS])
    return Result(
        error=Failure(
            RuntimeFailure.INVALID_ARGUMENT,
            int(RuntimeFailure.INVALID_ARGUMENT),
            f"unknown joint group: {group_id}",
        )
    )


class _JointGroupControllerEntity:
    """Internal adapter for one named Cruzr Y1 joint group."""

    def __init__(
        self,
        service: JointControlService,
        name: str,
        joint_ids: list[str],
    ) -> None:
        self._service = service
        self._name = name
        self._joint_ids = tuple(joint_ids)

    @property
    def name(self) -> str:
        return self._name

    @property
    def joint_ids(self) -> list[str]:
        return list(self._joint_ids)

    async def enable(self) -> Result[None, EnableJointError | TransportError]:
        return await self._service.enable(self.joint_ids)

    async def disable(self) -> Result[None, TransportError]:
        return await self._service.disable(self.joint_ids)

    def observe_statuses(self) -> StateView[JointStatusGroup, TransportError]:
        return self._service.observe_statuses(self.joint_ids)

    def observe_states(self) -> StateView[JointStateGroup, TransportError]:
        return self._service.observe_states(self.joint_ids)

    async def set_targets(
        self, targets: list[JointTarget]
    ) -> Result[None, SetJointTargetError | TransportError]:
        seen: set[str] = set()
        for target in targets:
            if target.joint_id not in self._joint_ids:
                return Result(
                    error=Failure(
                        SetJointTargetError.joint_not_found,
                        int(SetJointTargetError.joint_not_found),
                        f"joint {target.joint_id!r} is not in group {self._name!r}",
                    )
                )
            if target.joint_id in seen or (
                target.position is None and target.velocity is None and target.effort is None
            ):
                return Result(
                    error=Failure(
                        SetJointTargetError.invalid_target,
                        int(SetJointTargetError.invalid_target),
                        "target joint ids must be unique and each target must set a field",
                    )
                )
            seen.add(target.joint_id)
        return await self._service.set_targets(targets)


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
    name: str,
    joint_ids: list[str],
) -> Result[JointGroupController, RuntimeFailure]:
    """Validate group data before constructing the internal entity adapter."""
    if service is None or not name or not joint_ids or any(not joint_id for joint_id in joint_ids):
        return Result(
            error=Failure(
                RuntimeFailure.INVALID_ARGUMENT,
                int(RuntimeFailure.INVALID_ARGUMENT),
                "JointGroupControllerEntity needs a service, name and joints",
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
    return Result(value=_JointGroupControllerEntity(service, name, joint_ids))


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
