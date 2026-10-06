READ_ONLY = frozenset({"Observe", "GetEvents", "GetDamageLedger", "GetOccupancy", "DistanceBetween",
    "NearestSpeciesToPoint", "GetStorage", "GetRegionSnapshot", "GetSpawnConfig",
    "GetAdvancements", "GetCapabilities", "GetCameras", "Heartbeat"})


def retain(db, world, incarnation, limit, batch=128):
    """Keep current-incarnation identities and pending work; bound full replies."""
    row = db.execute("SELECT rowid FROM operations WHERE world=? ORDER BY rowid DESC LIMIT 1 OFFSET ?",
        (world, limit - 1)).fetchone()
    if row is None:
        return {"retired": 0, "expired": 0}
    cutoff = row[0]
    with db:
        retired = db.execute("""DELETE FROM operations WHERE rowid IN (
            SELECT rowid FROM operations INDEXED BY operations_completed_incarnation
            WHERE world=? AND rowid<? AND result IS NOT NULL
            AND incarnation<? LIMIT ?)""", (world, cutoff, incarnation, batch)).rowcount
        expired = db.execute("""UPDATE operations SET result=x'' WHERE rowid IN (
            SELECT rowid FROM operations INDEXED BY operations_full_results
            WHERE world=? AND rowid<? AND length(result)>0 LIMIT ?)""",
            (world, cutoff, batch)).rowcount
    return {"retired": retired, "expired": expired}
