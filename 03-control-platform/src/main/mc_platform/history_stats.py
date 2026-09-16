def counts(db):
    row=db.execute("SELECT count(*),sum(result IS NULL),sum(length(result)=0),sum(length(result)>0) FROM operations").fetchone()
    return dict(zip(('rows','pending','expired','full_results'),(v or 0 for v in row)))


def protected(db,worlds):
    pending=db.execute('SELECT world,incarnation,request FROM operations WHERE result IS NULL ORDER BY world,incarnation,request').fetchall()
    current={}
    for world in worlds:
        key=world['world_uuid'],world['incarnation']
        current[key]=db.execute('SELECT request FROM operations WHERE world=? AND incarnation=? ORDER BY request',key).fetchall()
    return pending,current
