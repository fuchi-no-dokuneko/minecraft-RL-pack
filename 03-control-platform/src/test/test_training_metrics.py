from types import SimpleNamespace
from uuid import uuid4
import pytest
from pydantic import ValidationError
from mc_contracts.errors import DomainError
from mc_platform.state import Registry
from mc_platform.training_metrics import MetricSample,TrainingMetrics


def fixture():
    registry=Registry();world=str(uuid4());episode=str(uuid4())
    registry.register(SimpleNamespace(world_uuid=world,incarnation=1),dict(episode_id=episode,tick=10))
    value=dict(job_id='dqn-test',sequence=1,worlds=[dict(world_uuid=world,incarnation=1,episode_id=episode,tick=10)],
        transitions=1000,elapsed_seconds=50,transitions_per_second=20,successes=2,loss=.2)
    return registry,TrainingMetrics(),value


def test_report_retry_is_single_sample():
    registry,store,value=fixture();sample=MetricSample(**value)
    first=store.publish(sample,registry)
    assert store.publish(sample,registry)==first
    assert len(store.listing()[0]['samples'])==1
    changed=MetricSample(**dict(value,loss=.3))
    with pytest.raises(DomainError):store.publish(changed,registry)


def test_reordered_reports_preserve_latest():
    registry,store,value=fixture()
    store.publish(MetricSample(**dict(value,sequence=2,transitions=2000)),registry)
    with pytest.raises(DomainError):store.publish(MetricSample(**value),registry)
    assert store.listing()[0]['latest']['transitions']==2000


def test_restarted_world_report_is_rejected():
    registry,store,value=fixture();registry.worlds[value['worlds'][0]['world_uuid']].incarnation=2
    with pytest.raises(DomainError):store.publish(MetricSample(**value),registry)
    assert store.listing()==[]


def test_training_history_is_bounded():
    registry,store,value=fixture()
    for sequence in range(300):store.publish(MetricSample(**dict(value,sequence=sequence)),registry)
    rows=store.listing()[0]['samples']
    assert len(rows)==256 and rows[0]['sequence']==44 and rows[-1]['sequence']==299


def test_nonfinite_loss_is_not_chart_data():
    _,_,value=fixture()
    with pytest.raises(ValidationError):MetricSample(**dict(value,loss=float('nan')))
