from mc_platform import instance_launch


def test_driver_receives_same_configured_endpoint(tmp_path,monkeypatch):
    from types import SimpleNamespace as NS
    captured=[]
    endpoint=dict(host='192.168.1.20',port=19443,ca='/shared/project/ca.crt')
    monkeypatch.setattr(instance_launch,'control',lambda root:endpoint)
    monkeypatch.setattr(instance_launch.subprocess,'Popen',lambda command,**kw:
        (captured.append(command) or NS(pid=123,wait=lambda:0)))
    monkeypatch.setattr(instance_launch.psutil,'Process',lambda pid:NS(create_time=lambda:1))
    result=instance_launch.launch(tmp_path,tmp_path,'a','world',2,25565,'full',{})
    assert '-Dmc.host=192.168.1.20' in captured[0]
    assert '-Dmc.port=19443' in captured[0] and '-Dmc.ca=/shared/project/ca.crt' in captured[0]
    assert result['world_uuid']=='world'
