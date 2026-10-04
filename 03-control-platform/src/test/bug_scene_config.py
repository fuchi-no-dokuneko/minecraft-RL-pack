def settings():
    def region(a,b,y0=80,y1=112):
        return dict(dimension_id='minecraft:overworld',xmin=a,zmin=a,ymin=y0,xmax=b,zmax=b,ymax=y1)
    return dict(world_region=region(16,48),score_region=region(16,48),target_region=region(32,33,80,82),
        foundation=dict(top_y=79,layers=['minecraft:bedrock']+['minecraft:andesite']*5),
        castle_template=dict(template_id='castle_smoke',placement_origin=[32,80,32],material='minecraft:oak_planks'),
        required_chunks=[[1,1],[1,2],[2,1],[2,2],[3,3]],spawn_regions=[],
        play_tick_rate=30,random_tick_speed=0,map_width=1024,map_height=1536,
        human_template=dict(game_mode='survival',max_health=24,attack_damage=2,armor=2,food=16,saturation=6,
            inventory=[dict(slot=0,stack=dict(item_id='minecraft:iron_sword',count=1)),
                       dict(slot=40,stack=dict(item_id='minecraft:shield',count=1))]))
