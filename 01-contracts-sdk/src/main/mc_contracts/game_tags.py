from enum import StrEnum


class GameToolType(StrEnum):
    CONTROL = 'game_control'
    PUBLIC = 'game_state_public'
    PRIVATE = 'game_state_private'
    ACT = 'game_act'
    OTHER = 'game_other'


def tool_type(name):
    if name in {'observe_actor','jev_observe'}:
        return GameToolType.PRIVATE
    if name.startswith(('acquire_', 'release_', 'transfer_', 'reset_')):
        return GameToolType.CONTROL
    if name in {'step_world','jev_step'} or name.startswith(('actor_', 'economy_')):
        return GameToolType.ACT
    if name.startswith(('observe_', 'metrics_')) or name in {'camera_list', 'camera_observe'}:
        return GameToolType.PUBLIC
    return GameToolType.OTHER
