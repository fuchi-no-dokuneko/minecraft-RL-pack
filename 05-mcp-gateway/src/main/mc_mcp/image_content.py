import base64
import json
import struct
import zlib
from mcp.types import ImageContent, TextContent


def content(result):
    frame=result.get('frame')
    if result.get('code')!='OK' or not frame:
        return [TextContent(type='text',text=json.dumps(result))]
    raw=base64.b64decode(frame['rgb'],validate=True)
    if frame['shape']!=[256,256,3] or frame['dtype']!='uint8' or len(raw)!=196608:
        raise ValueError('invalid platform RGB frame')

    def chunk(kind,data):
        return struct.pack('>I',len(data))+kind+data+struct.pack('>I',zlib.crc32(kind+data))

    scanlines=b''.join(b'\0'+raw[i:i+768] for i in range(0,len(raw),768))
    png=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>2I5B',256,256,8,2,0,0,0))
    png+=chunk(b'IDAT',zlib.compress(scanlines))+chunk(b'IEND',b'')
    metadata=dict(result,frame={k:v for k,v in frame.items() if k!='rgb'})
    return [TextContent(type='text',text=json.dumps(metadata)),
        ImageContent(type='image',mimeType='image/png',data=base64.b64encode(png).decode())]
