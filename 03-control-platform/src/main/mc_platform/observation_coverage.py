def enforce(result,args):
    if result.get('code')!='OK':return result
    wanted=args.get('observation',{})
    required=set(args.get('required_fields',[]))
    required.update(wanted.get('required_fields',[]))
    required.update(wanted.get('fields',[]))
    coverage=result.get('observation',result).get('coverage',{})
    missing=sorted(name for name in required if coverage.get(name)!='COMPLETE')
    if missing:
        return dict(result,code='OBSERVATION_UNAVAILABLE',missing_fields=missing,sampling='discard')
    return result
