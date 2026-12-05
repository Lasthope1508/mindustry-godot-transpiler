"""Register Map.getSteamID() (N2590, bundled).

Map.getSteamID() (Map.java:161-163) is the first
of the four bundled methods of N2590 (batch
C8-22 BACKUP-E, the Map steam family:
getSteamID reads the "steamid" tag raw,
steamTitle/steamDescription delegate into
name()/description(), steamTag is the constant
"map"):
    public String getSteamID(){
        return tags.get("steamid");
    }
on `public class Map implements
Comparable<Map>, Publishable` (Map.java:20).
A pure raw lookup: no hasTag guard, no
fallback -- Java tags.get("steamid") returns
null when the key is absent, and GD
Dictionary.get("steamid") returns null the
same way. One input symbol (tags, the StringMap
field `public final StringMap tags;`
(Map.java:24)) + one result symbol (steam_id).

The tags key is the lowercase one word
"steamid" -- never snaked to "steam_id" on
the tags-key side (draft C8-22 §5 trap 2).

NOT a twin-register: the distinctive body
literal `return tags.get("steamid");` is 0-hit
in ledger exact_exprs (main-thread verified).
The generic signature line `public String
getSteamID(){` is not quoted by any other
slice. One slice source for the method itself:
Map.java.

Bundled-slice note: this script registers ONLY
the Map steam ID. The other three methods
(steamTitle, steamDescription, steamTag) have
their own register scripts and merge into the
SAME N2590 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ",
the N1800/N1999 precedent); the merge is
idempotent and order preserving, so the scripts
run in Java order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
MAP = 'core/src/mindustry/maps/Map.java'
PROOF = '/root/C08MapGetSteamIDProof'
GET_STEAM_ID_OWNER = 'SourceMapState.source_map_get_steam_id_state'
TESTS = ['test_c08_map_get_steam_id_registration', 'test_all_c08_map_get_steam_id_input_evidence_is_exact', 'test_map_get_steam_id_state', 'test_reference_graph_and_actual_c08_map_get_steam_id']
# The 1 slice source the N2590 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/maps/Map.java',
]
TAGS_FIELD = '    public final StringMap tags;'
STEAM_ID_RETURN = '        return tags.get("steamid");'
EXACT_EXPRS = [
    '    public String getSteamID(){',
    STEAM_ID_RETURN,
    'public class Map implements Comparable<Map>, Publishable{',
]
JAVA_METHOD = 'Map.getSteamID()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Map.getSteamID() Windows Godot proof -- debt in GOAL.md section 5: the N2590 proof runs headless on Linux here and waits for a Windows Godot run.',
    'Map.getSteamID() is CLEAN, verified by the main thread (2026-12-05), no twin-register needed: java_method `Map.getSteamID()` is 0-hit, the body literal `return tags.get("steamid");` is 0-hit in ledger exact_exprs, and the registry has 0 `map_get_steam_id` symbols before this slice. No GD function computes the Map steam ID yet.',
    'The other Map methods of the N2590 bundle (steamTitle(), steamDescription(), steamTag()) are separate GD functions in the same slice, with their own register scripts -- this script ports ONLY the Map steam ID.',
    'The tags key is the lowercase one word "steamid" -- GD uses exactly "steamid", never snaked to "steam_id" on the tags-key side (draft C8-22 §5 trap 2). Unlike tag(), getSteamID() has NO hasTag guard and NO "Unknown" fallback: a missing key returns null (GD Dictionary.get returns null the same way).',
    'The frame carries the tags Dictionary -- never the live Map. addSteamID()/removeSteamID() (Map.java:166-188) mutate tags + fire events and are NOT in this slice.',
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
    def a(typ, expr, rule, source=MAP, **extra):
        return backed(typ, source, expr, rule, **extra)

    get_steam_id_inputs = {
        'tags': a('Dictionary', TAGS_FIELD, 'The map tags (Map.java:24, `public final StringMap tags;`): a StringMap of String values -- the GD frame carries it as a Dictionary with real String values (Dictionary Godot type-strict).'),
    }
    get_steam_id_outputs = {
        'steam_id': a('String', STEAM_ID_RETURN, 'The Steam workshop ID (Map.java:161-163, `return tags.get("steamid");`): the raw "steamid" tag value, or null when the key is absent (Java StringMap.get returns null; GD Dictionary.get returns null the same way -- no hasTag guard, no "Unknown" fallback).'),
    }
    return get_steam_id_inputs, get_steam_id_outputs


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
    get_steam_id_inputs, get_steam_id_outputs = definitions()

    entries = [
        ('N2590', GET_STEAM_ID_OWNER, 'source_map_get_steam_id_state', MAP, 'mindustry.maps.Map', JAVA_METHOD, get_steam_id_inputs, get_steam_id_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            # Zero params: skip the input schema entirely (the
            # N2486/N2422 precedent) -- an empty keys object fails
            # state-schema validation.
            if not keys:
                continue
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Map.getSteamID() state from Map.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Map.getSteamID() state from Map.java.'))
        all_names.extend(names)

    # The N2590 ledger entry is shared by the four bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2590', {})
    source_symbols.upsert_source_slice(GODOT, 'N2590', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), MAP),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.Map'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), GET_STEAM_ID_OWNER),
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
