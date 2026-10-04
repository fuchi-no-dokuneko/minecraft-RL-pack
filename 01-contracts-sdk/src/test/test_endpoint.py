import httpx
from mc_contracts.client import Client
from mc_contracts.endpoint import control


def test_configured_port_and_lan_origin_are_shared(tmp_path,monkeypatch):
    folder=tmp_path/'03-control-platform/config';folder.mkdir(parents=True)
    (folder/'config.yaml').write_text('app: test\n')
    (folder/'port-config.yaml').write_text('ports: [{port: 18443}]\n')
    monkeypatch.delenv('MC_CONTROL_URL',raising=False)
    monkeypatch.delenv('MC_CONTROL_CA',raising=False)
    assert control(tmp_path)['url']=='https://127.0.0.1:18443'
    monkeypatch.setenv('MC_CONTROL_URL','https://192.168.1.20:19443')
    monkeypatch.setenv('MC_CONTROL_CA','data/lan.crt')
    value=control(tmp_path)
    assert (value['host'],value['port'])==('192.168.1.20',19443)
    assert value['ca']==str(tmp_path/'03-control-platform/data/lan.crt')
    client=Client()
    try:assert str(client.http.base_url).rstrip('/')==value['url']
    finally:client.close()
