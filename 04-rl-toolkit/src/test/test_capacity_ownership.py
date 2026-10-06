"""A stale process receipt must never admit a reused PID into a sampler."""
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock
from mc_rl import capacity_resources as module


def test_only_owned_process_trees_are_tracked(monkeypatch):
    current=Mock(pid=10);world=Mock(pid=20);child=Mock(pid=21)
    world.children.return_value=[child]
    world.status.return_value=child.status.return_value='running'
    factory=Mock(return_value=current)
    monkeypatch.setattr(module.psutil,'Process',factory)
    monkeypatch.setattr(module.psutil,'cpu_percent',Mock())
    checked=[]
    def owned(path):
        checked.append(path)
        return world if path==Path('/project/02-minecraft-runtime/data/a/instance.json') else None
    monkeypatch.setattr(module,'owned',owned)
    meter=module.Resources(Path('/project'),['a'],['train-a'])
    assert set(meter.processes)=={10,20,21}
    assert len(checked)==4
    factory.assert_called_once_with()
    assert meter.roles[21]=='world:a'


def test_reused_pid_is_missing_before_any_measurement(monkeypatch):
    process=Mock();process.is_running.return_value=False
    meter=object.__new__(module.Resources);meter.processes={20:process};meter.roles={20:'world:a'}
    monkeypatch.setattr(module.psutil,'virtual_memory',lambda:SimpleNamespace(total=100,available=80))
    monkeypatch.setattr(module.psutil,'swap_memory',lambda:SimpleNamespace(used=0,sout=0))
    monkeypatch.setattr(module.psutil,'cpu_percent',lambda:0)
    monkeypatch.setattr(module.Path,'read_text',lambda _: 'oom_kill 0\n')
    gpu=Mock(return_value={});monkeypatch.setattr(module,'gpu_usage',gpu)
    assert meter.read()['processes']=={'20':{'missing':True}}
    process.memory_info.assert_not_called()
    process.name.assert_not_called()
    gpu.assert_called_once_with([])
