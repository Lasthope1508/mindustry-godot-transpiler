"""Register Map.compareTo(Map) (N2656, bundled).

Map.compareTo(Map) (Map.java:235-243) is one of
the six bundled maps/type compute methods of
N2656 (batch C8-36 SLOT-B5, Tier B, MIRROR):
    public int compareTo(Map map){
        int work = -Boolean.compare(workshop, map.workshop);
        if(work != 0) return work;
        int type = -Boolean.compare(custom, map.custom);
        if(type != 0) return type;
        int modes = Boolean.compare(Gamemode.pvp.valid(this), Gamemode.pvp.valid(map));
        if(modes != 0) return modes;

        return Strings.stripColors(name()).compareTo(Strings.stripColors(map.name()));
    }
on `public class Map implements Comparable<Map>,
Publishable` (Map.java:20). Frame: the three
Boolean.compare stages on precomputed bools, then
the precomputed stripColors-compare int -- Java
String.compareTo is magnitude, GD String.compare_to
is sign-only, so the frame takes the precomputed
compare int and GD never calls compare_to on the
raw strings. Depends on ShuffleMode.valid (A2,
N2651) + stripColors (N2626), both precomputed
here. GD home: SourceMapState.gd (canonical-only
for this method -- Map lives in maps/, not type/;
the merged N2656 contract still mirrors because
the other five methods live in type/).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD 86aa152d (2026-12-10)
that the java_method is 0-hit in the ledger
(whitespace-normalized, `(` terminator),
the decl+return pair is 0-hit in every slice's
exact_exprs, the registry has 0
`source_map_compare_to_state` symbols and the
GD symbol is 0-hit before this slice.

Bundled-slice note: this script registers ONLY
Map.compareTo(Map). The other five methods of the
bundle have their own register scripts and merge
into the SAME N2656 ledger entry (combined
java_method / godot_owner / runtime_proof joined
with "; ", the N1800/N2585 precedent); the merge
is idempotent and order preserving, so the scripts
run in bundle order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/Map.java'
PROOF = '/root/C08MapCompareToProof'
OWNER = 'SourceMapState.source_map_compare_to_state'
TESTS = ['test_c08_map_compare_to_registration', 'test_all_c08_map_compare_to_input_evidence_is_exact', 'test_map_compare_to_state', 'test_reference_graph_and_actual_c08_map_compare_to']
# The slice sources the N2656 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/maps/Map.java',
]
DECL = '    public int compareTo(Map map){'
FORMULA = '        int work = -Boolean.compare(workshop, map.workshop);'
EXACT_EXPRS = ['    public int compareTo(Map map){', '        int work = -Boolean.compare(workshop, map.workshop);', '        if(work != 0) return work;', '        int type = -Boolean.compare(custom, map.custom);', '        if(type != 0) return type;', '        int modes = Boolean.compare(Gamemode.pvp.valid(this), Gamemode.pvp.valid(map));', '        if(modes != 0) return modes;', '        return Strings.stripColors(name()).compareTo(Strings.stripColors(map.name()));', 'public class Map implements Comparable<Map>, Publishable{']
JAVA_METHOD = 'Map.compareTo(Map)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Map.compareTo(Map) Windows Godot proof -- debt in GOAL.md section 5: the N2656 proof runs headless on Linux here and waits for a Windows Godot run.',
    'Map.compareTo(Map) is CLEAN, verified by the main thread (2026-12-10, HEAD 86aa152d): java_method 0-hit (whitespace-normalized, `(` terminator), the decl+return pair 0-hit in ledger exact_exprs, the registry has 0 `source_map_compare_to_state` symbols before this slice, and the GD symbol is 0-hit. No twin-register needed.',
    'Frame (C8-30 SLOT-B5): The frame supplies the three Boolean.compare stages precomputed -- `workshop`/`other_workshop`, `custom`/`other_custom`, `pvp_valid`/`other_pvp_valid` (Gamemode.pvp.valid depends on ShuffleMode.valid, N2651) -- and the final name compare as `stripped_name_compare`, the precomputed Strings.stripColors(name()).compareTo(...) magnitude int (stripColors itself is N2626). GD never calls String.compare_to on the raw strings: Java compareTo is magnitude, GD compare_to is sign-only.',
    'Bundled-slice note: this script registers ONLY Map.compareTo(Map). The other five maps/type compute methods of the N2656 bundle have their own register scripts and merge into the SAME N2656 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'Boolean.compare is (a ? 1 : 0) - (b ? 1 : 0), so the workshop and custom stages are NEGATED in Java (-Boolean.compare): a workshop/custom map sorts BEFORE a non-workshop/non-custom one. The GD helper _bool_compare reproduces the un-negated compare; the negations stay in the function body.',
]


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
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'workshop': a('bool', FORMULA, 'Whether this map is a workshop map (Map.java:236, the first Boolean.compare stage), precomputed.'),
        'other_workshop': a('bool', FORMULA, 'Whether the other map is a workshop map (Map.java:236), precomputed.'),
        'custom': a('bool', '        int type = -Boolean.compare(custom, map.custom);', 'Whether this map is custom (Map.java:238, the second Boolean.compare stage), precomputed.'),
        'other_custom': a('bool', '        int type = -Boolean.compare(custom, map.custom);', 'Whether the other map is custom (Map.java:238), precomputed.'),
        'pvp_valid': a('bool', '        int modes = Boolean.compare(Gamemode.pvp.valid(this), Gamemode.pvp.valid(map));', 'Whether Gamemode.pvp is valid for this map (Map.java:240, the third Boolean.compare stage), precomputed.'),
        'other_pvp_valid': a('bool', '        int modes = Boolean.compare(Gamemode.pvp.valid(this), Gamemode.pvp.valid(map));', 'Whether Gamemode.pvp is valid for the other map (Map.java:240), precomputed.'),
        'stripped_name_compare': a('int', '        return Strings.stripColors(name()).compareTo(Strings.stripColors(map.name()));', 'The precomputed Strings.stripColors(name()).compareTo(Strings.stripColors(map.name())) magnitude int (Map.java:243); used only when all three bool stages tie.'),
    }
    method_outputs = {
        'compare': a('int', '        return Strings.stripColors(name()).compareTo(Strings.stripColors(map.name()));', 'The compare result (Map.java:236-243): -1/0/1 from the bool stages, or the precomputed name-compare magnitude int when they tie.')
    }
    return method_inputs, method_outputs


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
    method_inputs, method_outputs = definitions()

    entries = [
        ('N2656', OWNER, 'source_map_compare_to_state', JAVA_FILE, 'mindustry.maps.Map', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            if not keys:
                continue
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Map.compareTo(Map) state from Map.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Map.compareTo(Map) state from Map.java.'))
        all_names.extend(names)

    # The N2656 ledger entry is shared by the six bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2656', {})
    source_symbols.upsert_source_slice(GODOT, 'N2656', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.Map'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), OWNER),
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
