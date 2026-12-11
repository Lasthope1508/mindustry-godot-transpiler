"""Pinned proof graph authority, deliberately outside production compilation.

The synthetic overrides model the documented virtual/super/abrupt scenarios.
They are NOT Mindustry source classes or independently credited methods.
"""
import hashlib
from pathlib import Path
import re

from mindustry_port.generated_bindings import _code_without_strings_or_comments
from mindustry_port.value_cohorts import build_lvar_value_cohort, RESOURCE

PREFIX = 'res://tools/runtime_proofs/lvar_value_witnesses/'
# Independent scenario authority: a changed witness requires explicit review,
# not accepting its new self-reported digest or method metadata.
AUTHORITY = {
    'Parent': ('c8767e356aa4be3720afb91175181c158e9f1139585b407d27f3b82b7b61b162', 'Base', ['num', 'obj']),
    'Grandchild': ('7ea6ce989715b1b1a9e1b640b90ecb13511fef1e6d478f072fdb75a1ca15e0d0', 'Parent', ['num']),
    'NoOverride': ('2d13d321ab75134c54555cb456696435d4e442ad0dca9f5a37c79dcf1fefa406', 'Parent', []),
    'ObjOnly': ('a4612448ed3ab1679136880b3ba9b04013833e6ab75e31040b67ca28d79cbf65', 'Parent', ['obj']),
    'Malformed': ('478e36328878e3babd061e597cefb2006c83a9d484f77965e1ea1aee5b197940', 'Parent', ['num']),
}
ENROLLED = {'obj': ['Parent', 'Grandchild', 'NoOverride', 'ObjOnly'],
            'num': ['Parent', 'Grandchild', 'NoOverride', 'Malformed']}


def render_witness_cohort(project: Path, upstream_java: Path) -> str:
    base = build_lvar_value_cohort(project, upstream_java)
    hashes = {'Base': base['methods']['mindustry.logic.LVar.obj()'][0]['sha256']}
    resources = {'Base': RESOURCE, **{name: PREFIX + name + '.gd' for name in AUTHORITY}}
    aliases = {name: name + 'Ref' if name != 'Base' else name for name in resources}
    for name, (digest, parent, own) in AUTHORITY.items():
        raw = (project / resources[name].removeprefix('res://')).read_bytes().replace(b'\r\n', b'\n')
        if hashlib.sha256(raw).hexdigest() != digest:
            raise ValueError('unreviewed witness source: ' + name)
        text = raw.decode('utf8')
        code = _code_without_strings_or_comments(text)
        declarations = re.findall(r'^func (\w+)\(', code, re.M)
        if declarations != ['java_invoke_' + method + '__' for method in own]:
            raise ValueError('wrong own canonical declarations: ' + name)
        if not re.search(r'^extends +', code, re.M) or ('extends "' + resources[parent] + '"') not in text.splitlines():
            raise ValueError('wrong witness parent: ' + name)
        hashes[name] = digest
    lines = ['# Generated proof-only cohort. NEVER enroll in production.', 'extends RefCounted', '']
    for name, resource in resources.items():
        lines.append(f'const {aliases[name]} = preload("{resource}")')
    lines += ['', 'const METHODS := {']
    for method, names in ENROLLED.items():
        lines.append(f'\t"mindustry.logic.LVar.{method}()": [')
        for name in names:
            chain = [name]
            while chain[-1] != 'Base':
                chain.append(AUTHORITY[chain[-1]][1])
            digests = ', '.join('"' + hashes[item] + '"' for item in chain)
            lines += ['\t\t{"script": ' + aliases[name] + ', "chain": [' + ', '.join(aliases[item] for item in chain) + '],',
                      '\t\t "sha256": "' + hashes[name] + '", "chain_sha256": [' + digests + ']},']
        lines.append('\t],')
    return '\n'.join(lines + ['}', ''])
