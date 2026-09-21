from mc_contracts.task import TaskDefinition


class TaskEvaluator:
    """Pure game-fact reward; no NumPy, Gym or PyTorch dependency."""
    def __init__(self, definition=None):
        self.definition = definition or TaskDefinition()
        self.visited = set()
        self.success_paid = False
        self.initialized = False
        self.episode = None

    def reset(self, observation):
        if 'task_definition' in observation:
            self.definition=TaskDefinition.model_validate(observation['task_definition'])
        self.episode=tuple(observation.get(k) for k in ('world_uuid','incarnation','episode_id'))
        self.initialized = True
        self.visited = set(map(tuple, observation.get("visited_cells", [])))
        self.success_paid = False

    def synchronize(self,observation):
        key=tuple(observation.get(k) for k in ('world_uuid','incarnation','episode_id'))
        if not self.initialized or self.episode!=key:self.reset(observation)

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
