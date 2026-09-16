"""Create live combat, consumed resurrection, pregnancy and region state."""
def prepare(call):
    scene=call('InitScenario',data={'seed':712367})
    for q in [{'op':'materials'},{'op':'identified_gear','equipment_id':'persistent-gun'},
      {'op':'turret','ammo':9},{'op':'actor','actor_id':'monster','species':'humanoid'},
      {'op':'identified_gear','actor_id':'monster','equipment_id':'persistent-revived-gear'},
      {'op':'damage','actor_id':'monster','amount':100}]:call('Fixture',data=q)
    leases={}
    def action(actor,sequence,**data):
        if actor not in leases:leases[actor]=call('AcquireControl',actor_id=actor,controller='RL')['data']['lease']
        state=call('Observe')
        result=call('SubmitAction',episode_id=scene['data']['episode_id'],expected_tick=state['tick'],
          action={'actor_id':actor,'lease':leases[actor],'sequence':sequence,**data})
        call('Step',ticks=1,expected_tick=state['tick']);return result
    action('advanced',1,kind='ability',ability='resurrect',target_id='monster')
    call('SetSpawnConfig',expected_tick=call('Observe')['tick'],
      data={'scope':'west','frequency':2,'cap':50,'sources':['scheduled']})
    call('Fixture',data={'op':'regulator','actor_id':'monster','region':'east','sources':['natural'],'duration_ticks':100})
    action('monster',1,kind='ability',ability='region')
    for seq,data in enumerate([{'kind':'equip'},{'kind':'ability','ability':'breed','target_id':'monster'},
      {'kind':'shoot','target_id':'advanced'}],1):action('human',seq,**data)
    return leases
