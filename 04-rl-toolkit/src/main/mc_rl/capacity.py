import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import threading
import time
from .capacity_setup import setup
from .capacity_worker import worker
from .capacity_resources import Resources
from .capacity_report import report


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--world',action='append',required=True)
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--warmup',type=float)
    parser.add_argument('--duration',type=float)
    parser.add_argument('--observation',choices=('structured','rgb'),default='structured')
    parser.add_argument('--model',choices=('none','dqn'),default='none')
    parser.add_argument('--buffer-size',type=int,default=2048)
    parser.add_argument('--rgb-encoder',choices=('compact','nature','pooled','strided'),default='compact')
    parser.add_argument('--torch-threads',type=int,default=1)
    args=parser.parse_args();root=Path(__file__).resolve().parents[4]
    config,instances=setup(root,args)
    if config['model']=='dqn':
        import torch
        torch.set_num_threads(config['torch_threads'])
    args.output.mkdir(parents=True,exist_ok=True)
    (args.output/'configuration.json').write_text(json.dumps(config,indent=2))
    clock=[time.perf_counter()]
    barrier=threading.Barrier(len(instances)+1,action=lambda:clock.__setitem__(0,time.perf_counter()))
    meter=Resources(root,args.world,config.get('render_contexts',[]));samples=[]
    with ThreadPoolExecutor(max_workers=len(instances)) as pool:
        futures=[pool.submit(worker,info,config,args.output/f"{info['name']}.jsonl",barrier,clock) for info in instances]
        try:barrier.wait(timeout=180)
        except threading.BrokenBarrierError:pass
        with (args.output/'resources.jsonl').open('w') as output:
            while any(not future.done() for future in futures):
                row=dict(at=time.perf_counter()-clock[0],**meter.read());samples.append(row)
                output.write(json.dumps(row)+'\n');output.flush()
                time.sleep(1)
        results=[future.result() for future in futures]
    for result in results:
        result['rows']=[json.loads(line) for line in result.pop('path').read_text().splitlines()]
    result=report(config,results,samples)
    (args.output/'result.json').write_text(json.dumps(result,indent=2));print(json.dumps(result),flush=True)


if __name__=='__main__':main()
