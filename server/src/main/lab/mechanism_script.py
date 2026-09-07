ENTRIES=[{'at':at,'kind':'lever','x':-6,'z':z,'powered':powered}
 for at,powered in [(0,True),(12,False),(24,True),(36,False)] for z in range(10,19,2)]
ENTRIES += [
 {'at':0,'kind':'move','actor_id':'human','dx':.25,'dz':0},
 {'at':1,'kind':'shoot','actor_id':'human','target_id':'advanced'},
 {'at':10,'kind':'damage','actor_id':'monster','amount':100},
 {'at':11,'kind':'ability','actor_id':'advanced','ability':'resurrect','target_id':'monster'},
 {'at':12,'kind':'ability','actor_id':'human','ability':'breed','target_id':'monster'},
 {'at':33,'kind':'ability','actor_id':'advanced','ability':'summon'}]
