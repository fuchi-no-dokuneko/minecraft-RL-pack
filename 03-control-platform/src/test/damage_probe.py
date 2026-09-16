from gameplay_probe import GameplayProbe


class DamageProbe(GameplayProbe):
    def interact(self,frame,operation_id,ticks=1,look=None,**args):
        action=dict(frame,operation=dict(action_type='player_interact',args=dict(operation_id=operation_id,**args)))
        if look:action['look']=look
        return self.step(ticks,[action])

    def withdraw(self,frame,item):
        return self.step(1,[dict(frame,operation=dict(action_type='storage',args=dict(
            operation='withdraw',human_r_uuid=frame['actor_uuid'],item=item)))])

    def ledger(self,**args):
        first=self.call('GetDamageLedger',dict(page_size=1,**args))
        page=first;events=list(page['events'])
        while page.get('next_cursor') is not None:
            page=self.call('GetDamageLedger',dict(args,snapshot_id=first['snapshot_id'],
                page_size=1,after=page['next_cursor']))
            assert (page['total_damage'],page['tick'],page['snapshot_id'])==(first['total_damage'],first['tick'],first['snapshot_id'])
            events.extend(page['events'])
        assert len(events)==first['event_count']
        assert abs(sum(e['payload']['damage'] for e in events)-first['total_damage'])<1e-6
        assert len({e['event_id'] for e in events})==len(events)
        for event in events:
            p=event['payload']
            assert {'actor_uuid','life_index','source_kind','source_actor_uuid','source_life_index',
                'weapon_snapshot','attack_tick','damage_type_id','position','dimension_id','damage',
                'absorption_delta','health_before','health_after','instant_death'}<=p.keys(),p
            assert p['damage']==max(0,p['health_before']-p['health_after'])
            assert p['weapon_snapshot_coverage']=='COMPLETE'
        return first,events
