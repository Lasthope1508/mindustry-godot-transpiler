"""Register World.isInvalidMap() (N2600, bundled).

World.isInvalidMap() (World.java:60-62) is the third
of the three bundled methods of N2600 (batch C8-24
BACKUP-E, the PerfCounter + World trio): a pure field
read, `return invalidMap;` -- the frame passes only
the precomputed bool presence of the field invalidMap
(World.java:37, `private boolean generating,
invalidMap;`), never a live World object. The GD
function is the identity on that bool, returned in
the one-key envelope {"is_invalid_map": ...} as a
real TYPE_BOOL.

The slice is CLEAN -- no twin-register: the
signature `World.isInvalidMap()` is 0-hit in the
ledger, the body line `return invalidMap;` is 0-hit
in every slice's exact_exprs, the registry key
`world_is_invalid_map` is 0-hit, the GD symbol is
0-hit, and no slice's deferred_exprs reserves this
method. The closing `    }` in EXACT_EXPRS is a
generic literal shared by many slices (precedent:
N2548/N2549/N2550/N2551/N2558/N2559/N2562/N2563 all
carry it) -- not a twin. World.java lives under
core/, NOT type/ -- the merged contract goes into
the canonical source_api_contracts.json ONLY, never
into source_modules/type_api_contracts.json or
type_slices.json (the mirror-iff-"/type/" rule).

One GD function on the existing file
SourceWorldState.gd (home of the world state
functions, the N2565 precedent), placed FIRST in
the file -- before source_world_width_state
(N2565) -- by Java order in World.java (60 < 90).
The other two N2600 methods (rawValueMs,
rawValueNs) have their own register scripts and
merge into the SAME N2600 ledger entry (combined
java_method / godot_owner / runtime_proof joined
with "; ", the N1800/N1999 precedent).
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
WORLD = 'core/src/mindustry/core/World.java'
PROOF = '/root/C08WorldIsInvalidMapProof'
IS_INVALID_MAP_OWNER = 'SourceWorldState.source_world_is_invalid_map_state'
TESTS = ['test_c08_world_is_invalid_map_registration', 'test_all_c08_world_is_invalid_map_input_evidence_is_exact', 'test_world_is_invalid_map_state', 'test_reference_graph_and_actual_c08_world_is_invalid_map']
# The slice source the N2600 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/core/World.java',
]
EXACT_EXPRS = [
    '    public boolean isInvalidMap(){',
    '        return invalidMap;',
    '    }',
]
JAVA_METHOD = 'World.isInvalidMap()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Pure field read (World.java:61): `return invalidMap;` -- NO logic is copied beyond the field read. The frame passes only the precomputed bool invalid_map; the GD function is the identity on it.',
    'invalidMap is a field of World (World.java:37, `private boolean generating, invalidMap;`), NOT a parameter -- no World object is ever passed to the GD function.',
    'The result is a real bool (TYPE_BOOL), not int 1/0 -- the proof pins it with typeof (the N2583 lesson: bool != int is a script error in GDScript 4.6, so proofs compare bools with typeof, never `!=`).',
    'World.isInvalidMap() Windows Godot proof -- debt in GOAL.md section 5: the N2600 proof runs headless on Linux here and waits for a Windows Godot run.',
    'World.isGenerating() (World.java:248-250, N2580) reads the DIFFERENT field `generating` declared on the same line (World.java:37) -- NOT the same method and NOT a twin; isInvalidMap() was never reserved by any slice.',
]

RETURN_LINE = '        return invalidMap;'
INVALID_MAP_FIELD = '    private boolean generating, invalidMap;'


def _merge_combined(existing, own):
    parts = [part for part in (existing or '').split('; ') if part]
    if own not in parts:
        parts.append(own)
    return '; '.join(parts)


def _merge_list(existing, own_items):
    merged = list(existing or [])
    for item in own_items:
        if item not in merged:
            merged.append(item)
    return merged


def definitions():
    def a(typ, expr, rule, source=WORLD, **extra):
        return backed(typ, source, expr, rule, **extra)

    is_invalid_map_inputs = {
        'invalid_map': a('bool', INVALID_MAP_FIELD, 'Whether the loaded map is invalid (World.java:37, `private boolean generating, invalidMap;`): the precomputed bool presence of the invalidMap field -- the frame model of the private field, since Java allows it to be read only through the accessor; the GD function returns it unchanged.'),
    }
    is_invalid_map_outputs = {
        'is_invalid_map': a('bool', RETURN_LINE, 'Whether the loaded map is invalid (World.java:60-62, `return invalidMap;`): the invalid_map input itself -- a real bool (TYPE_BOOL), not int 1.'),
    }
    return is_invalid_map_inputs, is_invalid_map_outputs


def verify():
    """Check every EXACT_EXPRS line and every input/output
    java_expr appears verbatim in its upstream source, without
    touching any SSOT JSON. Exit 0 when all are present."""
    upstream = {}
    for source in SLICE_SOURCES:
        upstream[source] = (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8')
    missing = []
    for expr in EXACT_EXPRS:
        if not any(expr in text for text in upstream.values()):
            missing.append(expr)
    inputs_outputs = definitions()
    total = len(EXACT_EXPRS)
    for keys in inputs_outputs:
        total += len(keys)
        for field, meta in keys.items():
            source = meta['java_source']
            text = (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8')
            if meta['java_expr'] not in text:
                missing.append('%s: %s' % (field, meta['java_expr']))
    if missing:
        for expr in missing:
            print('MISSING: %s' % expr)
        print('%d/%d exprs present' % (total - len(missing), total))
        return 1
    print('%d/%d exprs present' % (total, total))
    return 0


def main():
    symbols = {}
    is_invalid_map_inputs, is_invalid_map_outputs = definitions()

    entries = [
        ('N2600', IS_INVALID_MAP_OWNER, 'source_world_is_invalid_map_state', WORLD, 'mindustry.core.World', JAVA_METHOD, is_invalid_map_inputs, is_invalid_map_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed World.isInvalidMap() state from World.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed World.isInvalidMap() state from World.java.'))
        all_names.extend(names)

    # The N2600 ledger entry is shared by the three bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2600', {})
    source_symbols.upsert_source_slice(GODOT, 'N2600', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), WORLD),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.core.World'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), IS_INVALID_MAP_OWNER),
        exact_exprs=_merge_list(existing.get('exact_exprs', []), EXACT_EXPRS),
        source_symbols=_merge_list(existing.get('source_symbols', []), all_names),
        tests=_merge_list(existing.get('tests', []), TESTS),
        runtime_proof=_merge_combined(existing.get('runtime_proof', ''), PROOF),
        deferred_exprs=_merge_list(existing.get('deferred_exprs', []), DEFERRED),
    ))

    source_symbols.upsert_source_symbols(GODOT, symbols)
    source_symbols.write_source_symbol_audit_report(GODOT)
    manifest = json.loads((GODOT / 'src/generated/source_ssot_modules.json').read_text(encoding='utf-8'))
    modules = manifest['modules']
    new_owners = {definition[1] for definition in entries}
    for name, module in modules.items():
        if module.get('canonical_module') == 'api_contracts':
            selected = source_ssot.build_extension_shard(GODOT, name)[module['root_key']]
            if new_owners.intersection(selected):
                optional = module.setdefault('optional_mirror_fields', [])
                if 'return_type' not in optional:
                    optional.append('return_type')
    source_ssot.write_registered_json(GODOT, 'module_manifest', manifest)
    for canonical in ['slice_ledger', 'api_contracts', 'state_schema', 'registry', 'audit_report', 'module_manifest']:
        for name, module in modules.items():
            if module.get('canonical_module') == canonical:
                source_ssot.write_registered_json(GODOT, name, source_ssot.build_extension_shard(GODOT, name))


if __name__ == '__main__':
    if '--verify' in sys.argv:
        sys.exit(verify())
    main()
