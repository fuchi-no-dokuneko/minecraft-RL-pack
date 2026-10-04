def align(name,rows,frames,duration):
    """Put result captions at their observed server tick, after retiming."""
    rows=[list(row) for row in rows]
    def at(test):
        return next(r['frame_index'] for r in frames if test(r['tick']))*duration/len(frames)
    if name=='shield':
        rows[0][1]=at(lambda tick:tick>1);rows[1][0]=at(lambda tick:tick==11)
    elif name=='transfer':
        boundary=at(lambda tick:tick==1)
        rows[1][1]=rows[2][0]=boundary
    elif name=='state2':
        rows[0][1]=at(lambda tick:tick>0)
        rows[1][0]=at(lambda tick:tick==10)
        rows[1][1]=rows[2][0]=at(lambda tick:tick==11)
        rows[2][1]=rows[3][0]=at(lambda tick:tick>11)
    elif name=='natural2':
        boundary=at(lambda tick:tick==frames[0]['tick']+10)
        rows[0][1]=rows[1][0]=boundary
    elif name=='target':
        rows[0][1]=rows[1][0]=at(lambda tick:tick==7)
    return rows
