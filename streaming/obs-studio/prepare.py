#!/usr/bin/env python3
from pathlib import Path
import json
root=Path(__file__).resolve().parent
for theme in ('dark','light'):
    data=json.loads((root/f'Plainroot-{theme}.template.json').read_text())
    for source in data['sources']:
        if source['id']=='image_source':
            relative=source['settings']['file'].split('__PLAINROOT_ROOT__/',1)[1]
            path=root/relative
            if not path.is_file(): raise FileNotFoundError(path)
            source['settings']['file']=str(path)
    output=root/f'Plainroot-{theme}.json'
    output.write_text(json.dumps(data,indent=2))
    print(output)
