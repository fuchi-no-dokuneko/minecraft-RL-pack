import statistics


def process_memory(config,resources):
    warm=config['warmup_seconds'];duration=config['measurement_seconds'];groups={}
    for sample in resources:
        amounts={}
        for process in sample['processes'].values():
            role=process.get('role','unknown');amounts[role]=amounts.get(role,0)+process.get('rss',0)
        for role,rss in amounts.items():groups.setdefault(role,[]).append((sample['at'],rss))
    result={}
    for role,rows in groups.items():
        first=[rss for at,rss in rows if warm<=at<warm+600]
        last=[rss for at,rss in rows if warm+duration-600<=at<warm+duration]
        ratio=statistics.mean(last)/statistics.mean(first) if first and last and duration>=1200 and statistics.mean(first)>0 else None
        result[role]=dict(peak_rss_bytes=max(rss for _,rss in rows),last_first_rss_ratio=ratio)
    return result
