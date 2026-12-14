"""Maps.saveMap(ObjectMap<String, String>) (N2763, bundled).

Maps.saveMap(ObjectMap<String, String>) (Maps.java:192-194) is one of the five Maps reload/preview
+ MapIO load context methods of N2763 (research C8-37
SLOT-B6, Tier B, canonical-only -- maps/ and io/ have
no /type/, nothing mirrors into the type JSONs).

Frame: base_tags descriptor + saved-map descriptor; GD delegates to the 2-arg sibling descriptor with embedAssets=true verbatim; the heavy 2-arg body is not slotted.

GD home: stem convention wins over the draft's single
SourceMapsState home -- maps_* and map_preview_loader_*
stems live in SourceMapsState.gd (the existing
map_preview_loader_get_dependencies sibling), map_io_*
in SourceTypeIOState.gd (the N2761 precedent); inserted
in Java order around existing siblings. Canonical-only,
no mirror.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD d1609902 (2026-12-14) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator), the
decl+body pair 0-hit in every slice's exact_exprs
(the texture-dispose fragment in Maps.reload differs
in indentation from the N2744 removeMap lines and is
not a twin), the registry has 0
`source_maps_save_map_state` symbols, planned files absent,
and the GD symbol 0-hit before this slice.
Map.addSteamID/removeSteamID (twin-risk via N2730)
are NOT touched; MapIO.loadMap(Map) from N2761 is a
different overload and its exact_exprs are not quoted.

Bundled-slice note: this script registers ONLY
Maps.saveMap(ObjectMap<String, String>). The other four methods of the bundle have
their own register scripts and merge into the SAME
N2763 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the
N1800/N2585 precedent); the merge is idempotent and
order preserving, so the scripts run in bundle order
and any single run leaves the entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/Maps.java'
PROOF = '/root/C08MapsSaveMapProof'
OWNER = 'SourceMapsState.source_maps_save_map_state'
TESTS = ['test_c08_maps_save_map_registration', 'test_all_c08_maps_save_map_input_evidence_is_exact', 'test_maps_save_map_state', 'test_reference_graph_and_actual_c08_maps_save_map']
SLICE_SOURCES = [
    'core/src/mindustry/maps/Maps.java',
]
EXACT_EXPRS = ['    public Map saveMap(ObjectMap<String, String> baseTags){', '        return saveMap(baseTags, true);']
JAVA_METHOD = 'Maps.saveMap(ObjectMap<String, String>)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 6 entries.
DEFERRED = ['Maps.saveMap(ObjectMap<String, String>) Windows Godot proof -- debt in GOAL.md section 5: the N2763 proof runs headless on Linux here and waits for a Windows Godot run.', 'Maps.saveMap(ObjectMap<String, String>) is CLEAN, verified FREE-check 6 steps at HEAD d1609902 (2026-12-14): java_method 0-hit (whitespace-normalized, `(` terminator), decl+body pair 0-hit in ledger exact_exprs (texture-dispose fragment in reload differs in indentation from N2744 removeMap, not a twin), registry 0 `source_maps_save_map_state` symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed. Map.addSteamID/removeSteamID twin-risk and MapIO.loadMap(Map) exact_exprs from N2761 are NOT touched/quoted.', 'Frame (research C8-37 SLOT-B6): base_tags descriptor + saved-map descriptor; GD delegates to the 2-arg sibling descriptor with embedAssets=true verbatim; the heavy 2-arg body is not slotted.', "Bundled-slice note: this script registers ONLY Maps.saveMap(ObjectMap<String, String>). The other four methods of the N2763 bundle (Maps.reload(), Maps.saveMap(ObjectMap<String, String>), Maps.createAllPreviews(), MapPreviewLoader.checkPreviews(), MapIO.loadMap(Map, WorldContext)) have their own register scripts and merge into the SAME N2763 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", "GD home deviation: stem convention wins over the draft's single SourceMapsState home -- maps_* and map_preview_loader_* stems live in SourceMapsState.gd (existing map_preview_loader_get_dependencies sibling), map_io_* in SourceTypeIOState.gd (N2761 precedent); functions inserted in Java order around existing siblings. Canonical-only: maps/ and io/ have no /type/, no mirror.", 'Maps.saveMap(ObjectMap<String, String>) live side effects (texture dispose, list clear, app post, SaveIO.load) are descriptor ops only; no live Map/Texture/WorldContext object is ported.']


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
        'base_tags': a('Dictionary', '    public Map saveMap(ObjectMap<String, String> baseTags){', 'baseTags descriptor forwarded by identity.'),
        'saved_map': a('Variant', '        return saveMap(baseTags, true);', 'Map descriptor returned by the 2-arg sibling (precomputed).'),
    }
    method_outputs = {
        'map': a('Variant', '        return saveMap(baseTags, true);', 'Saved map descriptor, identity passthrough.'),
        'embed_assets': a('bool', '        return saveMap(baseTags, true);', 'embedAssets argument, always true.'),
        'ops': a('Array', '        return saveMap(baseTags, true);', 'Delegate descriptor op save_map with base_tags identity.'),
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
        ('N2763', OWNER, 'source_maps_save_map_state', JAVA_FILE, 'mindustry.maps.Maps', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Maps.saveMap(ObjectMap<String, String>) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Maps.saveMap(ObjectMap<String, String>) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2763', {})
    source_symbols.upsert_source_slice(GODOT, 'N2763', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.Maps'),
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
