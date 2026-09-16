"""Exact integers and normalized decimal JSON used by the region snapshot digest."""
import json
from decimal import Decimal

def encode(value):
    if isinstance(value,dict):
        return '{'+','.join(json.dumps(k,ensure_ascii=False)+':'+encode(value[k]) for k in sorted(value))+'}'
    if isinstance(value,list):return '['+','.join(encode(v) for v in value)+']'
    if isinstance(value,(int,float,Decimal)) and not isinstance(value,bool):
        number=Decimal(str(value));text=format(number,'f')
        if '.' in text:text=text.rstrip('0').rstrip('.')
        return '0' if number==0 else text
    return json.dumps(value,ensure_ascii=False,separators=(',',':'))
