"""Lock generated Loom contents independently of nonrepeatable ZIP headers."""
import argparse,json,xml.etree.ElementTree as ET
from pathlib import Path
from fresh_locks import loom_hashes

p=argparse.ArgumentParser();p.add_argument('reference');a=p.parse_args()
root=Path.cwd();prior=Path(a.reference)
ns='https://schema.gradle.org/dependency-verification'
ET.register_namespace('',ns)
for app in ['02-minecraft-runtime','06-camera-runtime','09-camera-debug']:
    output=root/'fan-out/uat20261006-run/closure/gradle'/app
    rows=loom_hashes(prior/app/'.gradle/loom-cache/remapped_mods')
    (output/'loom-content.json').write_text(json.dumps(rows,indent=2))
    path=output/'gradle/verification-metadata.xml';tree=ET.parse(path)
    config=tree.getroot().find('{'+ns+'}configuration')
    trust=config.find('{'+ns+'}trusted-artifacts')
    if trust is None:trust=ET.SubElement(config,'{'+ns+'}trusted-artifacts')
    groups={c.attrib['group'] for c in tree.getroot().find('{'+ns+'}components')
        if c.attrib['group'].startswith('net_fabricmc_yarn_1_21_1_1_21_1_build_3_v2.')}
    assert groups,app
    for group in sorted(groups):
        if not any(x.get('group')==group for x in trust):
            ET.SubElement(trust,'{'+ns+'}trust',group=group,
                reason='Local Loom output: locked entry contents verified by fresh_locks.py; upstream inputs retain SHA256 verification')
    ET.indent(tree,space='   ');tree.write(path,encoding='UTF-8',xml_declaration=True)
    print(app,len(rows),'generated JAR content hashes;',len(groups),'local groups')
