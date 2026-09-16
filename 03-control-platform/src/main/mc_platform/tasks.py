from dataclasses import dataclass


@dataclass
class TaskDefinition:
    exploration: float = 0.01
    success: float = 20.0
    tick_limit: int = 2000


class TaskEvaluator:
    """Pure game-fact reward; no NumPy, Gym or PyTorch dependency."""
    def __init__(self, definition=None):
        self.definition = definition or TaskDefinition()
        self.visited = set()
        self.success_paid = False
        self.initialized = False

    def reset(self, observation):
        self.initialized = True
        self.visited = set(map(tuple, observation.get("visited_cells", [])))
        self.success_paid = False

    def evaluate(self, result):
        obs = result["observation"]
        visited = set(map(tuple, obs.get("visited_cells", [])))
        new_cells = len(visited - self.visited)
        success = result.get("end_reason") == "SUCCESS" and not self.success_paid
        terms = dict(exploration=self.definition.exploration * new_cells,
                     success=self.definition.success * int(success))
        self.visited |= visited
        self.success_paid |= success
        return dict(result, reward=sum(terms.values()), reward_terms=terms,
                    new_cells=new_cells)
