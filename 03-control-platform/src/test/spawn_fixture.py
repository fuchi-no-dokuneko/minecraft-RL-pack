def region(name,xmin,xmax,priority=0):
    return dict(region_id=name,priority=priority,region=dict(dimension_id="minecraft:overworld",xmin=xmin,ymin=64,zmin=-16,xmax=xmax,ymax=96,zmax=16),multipliers={},cap=dict(zombie_r=10))
