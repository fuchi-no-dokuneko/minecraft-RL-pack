from trade_probe import TradeProbe

t=TradeProbe('b','native-trade-fixture')
try:
    t.setup(open_menu=False)
    t.call('SetCamera',dict(camera_id='uat',mode='first_person',actor_uuid=t.frame['actor_uuid'],fov=70))
finally:t.close()
print('NATIVE_TRADE_FIXTURE_READY',flush=True)
