"""Register Maps.getShuffleMode() (N2588).

Maps.getShuffleMode() (Maps.java:55-57) is one
slice (batch C8-22 SLOT-C, the maps-cluster
opener per draft C8-22 §3 and C8-19 §8): a
single pure accessor -- `return shuffleMode;`
-- on the field `private ShuffleMode shuffleMode
= ShuffleMode.all;` (Maps.java:48).
ShuffleMode is an inner enum of Maps
(Maps.java:493-497) with 4 values in order:
none, all, custom, builtin -- each carries a
live MapProvider lambda, which is NOT ported;
only this field accessor is. The frame passes
the precomputed enum name as a String, and the
GD function returns "ShuffleMode." + name (the
ContentType precedent of N2493/N2581/N2582: GD
returns the simple enum name, not the
fully-qualified inner-enum name
"Maps.ShuffleMode.all" -- main-thread decision
at number assignment).

One input symbol (shuffle_mode, the precomputed
enum name, a String) + one result symbol
(shuffle_mode, the qualified enum name). The
GD home is the NEW file SourceMapsState.gd --
the first maps-cluster file; later Map/Maps
slices append after this function in Java
order. One slice source: Maps.java.

This slice is CLEAN -- no twin-register: the
method body as a whole is 0-hit in the ledger
(java_method exact 0-hit, body literal
`return shuffleMode;` 0-hit, no deferred
mentions it).
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
MAPS = 'core/src/mindustry/maps/Maps.java'
PROOF = '/root/C08MapsGetShuffleModeProof'
SHUFFLE_MODE_OWNER = 'SourceMapsState.source_maps_get_shuffle_mode_state'
TESTS = ['test_c08_maps_get_shuffle_mode_registration', 'test_all_c08_maps_get_shuffle_mode_input_evidence_is_exact', 'test_maps_get_shuffle_mode_state', 'test_reference_graph_and_actual_c08_maps_get_shuffle_mode']
# The slice source the N2588 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/maps/Maps.java',
]
EXACT_EXPRS = [
    '    public ShuffleMode getShuffleMode(){',
    '        return shuffleMode;',
    '    public enum ShuffleMode implements MapProvider{',
]
JAVA_METHOD = 'Maps.getShuffleMode()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'The ShuffleMode enum values carry live MapProvider lambdas (Maps.java:493-497): none returns null, all/custom/builtin call next() over Vars.maps.defaultMaps()/customMaps() -- live map selection, NOT ported. This slice ports ONLY the field accessor getShuffleMode(); the lambdas stay deferred to a later live-path slice (draft C8-22 §6.6).',
    'The GD return is the simple enum name "ShuffleMode.all" (main-thread decision at number assignment, ContentType precedent N2493/N2581/N2582), NOT the fully-qualified inner-enum name "Maps.ShuffleMode.all" -- the proof pins all 4 values in the simple form.',
    'The frame passes the enum name as a precomputed String (Maps.java:48, `private ShuffleMode shuffleMode = ShuffleMode.all;`): the GD function never receives the ShuffleMode enum value itself and never constructs one -- the input symbol backs the field line, and the rule text records the name mapping.',
    'The default field value is ShuffleMode.all (Maps.java:48): a fresh Maps instance reports "ShuffleMode.all" until setShuffleMode() changes it -- setShuffleMode() is a mutator, NOT ported here.',
    'Maps.getShuffleMode() Windows Godot proof -- debt in GOAL.md section 5: the N2588 proof runs headless on Linux here and waits for a Windows Godot run.',
]

FIELD_LINE = '    private ShuffleMode shuffleMode = ShuffleMode.all;'
RETURN_LINE = '        return shuffleMode;'


def definitions():
    def a(typ, expr, rule, source=MAPS, **extra):
        return backed(typ, source, expr, rule, **extra)

    shuffle_mode_inputs = {
        'shuffle_mode': a('String', FIELD_LINE, 'The shuffle mode as a precomputed enum name (Maps.java:48, `private ShuffleMode shuffleMode = ShuffleMode.all;`): one of "none"/"all"/"custom"/"builtin" -- the frame passes the name, never the enum value itself; the GD function qualifies it with the "ShuffleMode." prefix.'),
    }
    shuffle_mode_outputs = {
        'shuffle_mode': a('String', RETURN_LINE, 'The shuffle mode as a qualified enum name (Maps.java:56, `return shuffleMode;`): "ShuffleMode." + the precomputed name -- the simple enum name per the ContentType precedent, not "Maps.ShuffleMode.all".'),
    }
    return shuffle_mode_inputs, shuffle_mode_outputs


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
    shuffle_mode_inputs, shuffle_mode_outputs = definitions()

    entries = [
        ('N2588', SHUFFLE_MODE_OWNER, 'source_maps_get_shuffle_mode_state', MAPS, 'mindustry.maps.Maps', JAVA_METHOD, shuffle_mode_inputs, shuffle_mode_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Maps.getShuffleMode() state from Maps.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Maps.getShuffleMode() state from Maps.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2588'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2588', dict(status='done', java_source=MAPS, java_class='mindustry.maps.Maps', java_method=JAVA_METHOD, godot_owner=SHUFFLE_MODE_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2588'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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
