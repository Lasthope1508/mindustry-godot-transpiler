"""MapObjectives.TextureMarker.setTexture(Object) (N2769, bundled).

MapObjectives.TextureMarker.setTexture(Object) is one of the five MapObjectives marker
texture methods of N2769 (research C8-37 SLOT-B12,
Tier B, canonical-only -- game/ has no /type/,
nothing mirrors into the type JSONs).

Frame: texture.value assigned first (identity), headless guard returns before any region work, fetchedRegion created only when null, lookupRegion descriptor with the frame-precomputed lookup result as the fetched region.

GD home: stem convention -- all five in SourceMapObjectivesState.gd in Java order (read 810 after write 805; TextureMarker.setTexture 1269 after texture control; QuadMarker.setTexture 1331 + unmap 1356 after quad control, before setPos 1361; prepareTexture 1415 after setUv, before TextureHolder.write). Canonical-only: game/ has no /type/, no mirror.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD 91094702 (2026-12-14) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator, shorthand
forms too), the decl+body pair 0-hit in every
slice's exact_exprs, the registry has 0
`source_map_objectives_texture_marker_set_texture_state` symbols, planned files
absent, and the GD symbol 0-hit before this slice.

Bundled-slice note: this script registers ONLY
MapObjectives.TextureMarker.setTexture(Object). The other four methods of the
bundle have their own register scripts and merge
into the SAME N2769 ledger entry (combined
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
JAVA_FILE = 'core/src/mindustry/game/MapObjectives.java'
PROOF = '/root/C08MapObjectivesTextureMarkerSetTextureProof'
OWNER = 'SourceMapObjectivesState.source_map_objectives_texture_marker_set_texture_state'
TESTS = ['test_c08_map_objectives_texture_marker_set_texture_registration', 'test_all_c08_map_objectives_texture_marker_set_texture_input_evidence_is_exact', 'test_map_objectives_texture_marker_set_texture_state', 'test_reference_graph_and_actual_c08_map_objectives_texture_marker_set_texture']
SLICE_SOURCES = [
    'core/src/mindustry/game/MapObjectives.java',
]
EXACT_EXPRS = ['        public void setTexture(Object texture){', '            this.texture.value = texture;', '            if(headless) return;', '            if(fetchedRegion == null) fetchedRegion = new TextureRegion();', '            lookupRegion(texture, fetchedRegion);']
JAVA_METHOD = 'MapObjectives.TextureMarker.setTexture(Object)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 6 entries.
DEFERRED = ['MapObjectives.TextureMarker.setTexture(Object) Windows Godot proof -- debt in GOAL.md section 5: the N2769 proof runs headless on Linux here and waits for a Windows Godot run.', 'MapObjectives.TextureMarker.setTexture(Object) is CLEAN, verified FREE-check 6 steps at HEAD 91094702 (2026-12-14): java_method 0-hit (whitespace-normalized, `(` terminator, shorthand forms too -- shorthand read hits are SpawnGroup.read/TeamRules.read, other classes), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_map_objectives_texture_marker_set_texture_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed. Decl/body lines shared between TextureMarker.setTexture and QuadMarker.setTexture are within this same bundle and dedupe in the merged entry.', 'Frame: texture.value assigned first (identity), headless guard returns before any region work, fetchedRegion created only when null, lookupRegion descriptor with the frame-precomputed lookup result as the fetched region. (research C8-37 SLOT-B12)', 'Canonical-only slice: game/ has no /type/ segment, so nothing mirrors into the type JSONs (the N2761-N2768 precedent).', "Bundled-slice note: this script registers ONLY MapObjectives.TextureMarker.setTexture(Object). The other four methods of the N2769 bundle (MapObjectives.ObjectiveMarker.read(Json, JsonValue), MapObjectives.TextureMarker.setTexture(Object), MapObjectives.QuadMarker.setTexture(Object), MapObjectives.QuadMarker.unmap(float, float, float), MapObjectives.prepareTexture(ObjectiveMarker, Object)) have their own register scripts and merge into the SAME N2769 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- all five in SourceMapObjectivesState.gd in Java order (read 810 after write 805; TextureMarker.setTexture 1269 after texture control; QuadMarker.setTexture 1331 + unmap 1356 after quad control, before setPos 1361; prepareTexture 1415 after setUv, before TextureHolder.write). Canonical-only: game/ has no /type/, no mirror.']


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
        'marker': a('Dictionary', '        public void setTexture(Object texture){', 'This marker descriptor; copied, input not mutated.'),
        'texture': a('Variant', '            this.texture.value = texture;', 'Texture object assigned to texture.value; identity preserved.'),
        'headless': a('bool', '            if(headless) return;', 'Headless flag guard.'),
        'fetched_region': a('Variant', '            if(fetchedRegion == null) fetchedRegion = new TextureRegion();', 'Current fetchedRegion descriptor, or null.'),
        'lookup_result': a('Variant', '            lookupRegion(texture, fetchedRegion);', 'Region after lookupRegion writes into fetchedRegion, precomputed.'),
    }
    method_outputs = {
        'marker': a('Dictionary', '            this.texture.value = texture;', 'Marker copy with texture_value set.'),
        'texture': a('Variant', '            this.texture.value = texture;', 'The assigned texture, identity preserved.'),
        'headless': a('bool', '            if(headless) return;', 'Echo of the headless guard.'),
        'fetched_region': a('Variant', '            lookupRegion(texture, fetchedRegion);', 'Input region when headless, else the lookup result.'),
        'created_fetched_region': a('bool', '            if(fetchedRegion == null) fetchedRegion = new TextureRegion();', 'True only when a fresh TextureRegion was created.'),
        'calls': a('Array', '            lookupRegion(texture, fetchedRegion);', 'lookup_region op, empty when headless.'),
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
        ('N2769', OWNER, 'source_map_objectives_texture_marker_set_texture_state', JAVA_FILE, 'mindustry.game.MapObjectives.TextureMarker', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed MapObjectives.TextureMarker.setTexture(Object) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed MapObjectives.TextureMarker.setTexture(Object) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2769', {})
    source_symbols.upsert_source_slice(GODOT, 'N2769', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.game.MapObjectives.TextureMarker'),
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
