"""Bound retention work without removing current request deduplication keys."""


def ensure(db):
    db.execute('CREATE INDEX IF NOT EXISTS operations_full_results '
        'ON operations(world) WHERE length(result)>0')
    db.execute('CREATE INDEX IF NOT EXISTS operations_completed_incarnation '
        'ON operations(world,incarnation) WHERE result IS NOT NULL')
