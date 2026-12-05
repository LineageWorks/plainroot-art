#!/usr/bin/env python3
"""Generate opt-in dynamic scene layers from the approved static SVG masters."""
from pathlib import Path
import xml.etree.ElementTree as ET
import json
ET.register_namespace('', 'http://www.w3.org/2000/svg')
root=Path(__file__).resolve().parent
manifest=json.loads((root/'scene-manifest.json').read_text())
ns='{http://www.w3.org/2000/svg}'
names=['sky','clouds','landscape','foreground','effects']
def write(path, node):
    ET.ElementTree(node).write(path, encoding='unicode')
for device in manifest['sizes']:
    for condition in manifest['conditions']:
        folder=root/'scenes'/device/condition
        source=ET.parse(folder/'scene.svg').getroot()
        layers=[[] for _ in names]
        phase=0
        for node in source:
            tag=node.tag.removeprefix(ns)
            if phase==0 and tag=='g' and 'fill' in node.attrib: phase=1
            if phase<=1 and tag=='polygon': phase=2
            if phase==2 and tag=='path': phase=3
            elif phase==3 and not (tag=='g' and 'transform' in node.attrib): phase=4
            layers[phase].append(node)
        if not layers[2] or not layers[3]:
            raise ValueError(f'Unexpected scene structure: {folder}')
        animated=ET.Element(source.tag,source.attrib)
        for name,nodes in zip(names,layers):
            layer=ET.Element(source.tag,source.attrib)
            layer.extend(nodes)
            write(folder/(name+'.svg'),layer)
            group=ET.SubElement(animated,ns+'g',{'id':'layer-'+name})
            group.extend(nodes)
            if name=='clouds' and nodes:
                ET.SubElement(group,ns+'animateTransform',dict(attributeName='transform',type='translate',values='0 0;18 0;0 0',dur='48s',repeatCount='indefinite'))
            if name=='effects' and condition in ('rain','thunderstorm','snow'):
                ET.SubElement(group,ns+'animateTransform',dict(attributeName='transform',type='translate',values='0 0;-10 25;0 0',dur='5s' if condition=='snow' else '0.8s',repeatCount='indefinite'))
            if name=='effects' and condition=='fog':
                ET.SubElement(group,ns+'animate',dict(attributeName='opacity',values='1;.65;1',dur='18s',repeatCount='indefinite'))
        write(folder/'animated.svg',animated)
