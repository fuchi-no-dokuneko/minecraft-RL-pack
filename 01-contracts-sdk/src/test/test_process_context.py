import argparse
import pytest
from mc_contracts.process import context_id


@pytest.mark.parametrize('value',['uat','train','train-a','train-b','worker_01'])
def test_native_context_names(value):
    assert context_id(value)==value


@pytest.mark.parametrize('value',['../a','/tmp/a','a/b','a b','TRAIN','abcdefghij',''])
def test_context_cannot_escape_directory_or_player_name(value):
    with pytest.raises(argparse.ArgumentTypeError):context_id(value)
