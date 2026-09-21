import {readFileSync,writeFileSync} from 'node:fs';
import {StepRequest} from '../../.local-tool-app/generated-typescript/mcwire/world.ts';

const [input,output]=process.argv.slice(2);
const request=StepRequest.fromJSON(JSON.parse(readFileSync(input,'utf8')));
writeFileSync(output,StepRequest.encode(request).finish());
