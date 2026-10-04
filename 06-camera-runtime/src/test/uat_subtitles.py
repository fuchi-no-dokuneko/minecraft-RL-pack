"""Write ASS captions outside the center of the native demonstration."""
HEADER='''[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Header,Noto Sans CJK TC,34,&H00FFFFFF,&H00FFFFFF,&H00101823,&H90101823,-1,0,0,0,100,100,0,0,3,8,0,7,40,40,80,1
Style: Card,Noto Sans CJK TC,46,&H00FFFFFF,&H00FFFFFF,&H00101823,&H00101823,0,0,0,0,100,100,0,0,1,0,0,7,130,130,190,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''

def timestamp(seconds):
    n=round(seconds*100)
    return f'{n//360000}:{n//6000%60:02}:{n//100%60:02}.{n%100:02}'

def write(path,rows,card=False):
    lines=[HEADER]
    for start,end,text in rows:
        assert end>start and '{' not in text
        text=text.replace('\n',r'\N')
        style='Card' if card else 'Header'
        lines.append(f'Dialogue: 0,{timestamp(start)},{timestamp(end)},{style},,0,0,0,,{text}\n')
    path.write_text(''.join(lines))
