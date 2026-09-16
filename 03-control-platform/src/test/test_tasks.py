from mc_platform.tasks import TaskEvaluator


def result(cells, end=""):
    return {"observation": {"visited_cells": cells}, "end_reason": end}


def test_exploration_excludes_initial_revisits_and_pays_success_once():
    task = TaskEvaluator()
    task.reset({"visited_cells": [[0, 0], [0, 1]]})
    cells = [[0, 0], [0, 1], [1, 1], [1, 2], [1, 3]]
    assert task.evaluate(result(cells))["reward"] == .03
    assert task.evaluate(result(cells))["reward"] == 0
    assert task.evaluate(result(cells, "SUCCESS"))["reward"] == 20
    assert task.evaluate(result(cells, "SUCCESS"))["reward"] == 0
    task.reset({"visited_cells": [[0, 0]]})
    assert task.evaluate(result([[0, 0]], "SUCCESS"))["reward"] == 20
