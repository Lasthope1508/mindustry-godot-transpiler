"""MapObjectives.TextureHolder.read(Json,JsonValue) (N2842, bundled).

MapObjectives.TextureHolder.read(Json,JsonValue) is one of the three methods of N2842 (research C8-40 SLOT-B19, Tier B, MIRROR): DataImagePacker.printStats(PixmapPacker,PixmapPacker), MapObjectives.TextureHolder.read(Json,JsonValue), UnitType.cellColor(Unit).
Frame: descriptor (file/Pixmap/Json) confirmed by main thread at numbering N2842 per precedents N2761 Pixmap-frame, N2801, N2817 Json callee-result, N2822, N2831; descriptor values only, no live Pixmap/Json/unit object is ported; no F1-F6, no twin-register.
FREE-check 6 steps at HEAD 6553a844 (2026-12-18): java_method exact + prefix + shorthand/bare 0-hit (printStats only as the call line owned by N2841 pack, dependency evidence not re-claimed; TextureHolder.write N2741 is the sibling, read absent; cellColor 0-hit), decl+body distinctive lines 0-hit in ledger exact_exprs, registry stem 0-hit, planned files absent, GD symbol 0-hit, N2842 free, ledger 2305 / registry 22087 / mirror contracts 121 before slice. No twin.
Bundled-slice note: the three N2842 methods have their own register scripts merging into the SAME N2842 ledger entry (combined fields joined with '; '); merge idempotent and order preserving.
MIRROR bundle: bundle java_source contains /type/ (UnitType), so after all three register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.
GD home per draft stem: SourceMapObjectivesState.gd in Java order.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/MapObjectives.java'
PROOF = '/root/C08TextureHolderReadProof'
OWNER = 'SourceMapObjectivesState.source_map_objectives_texture_holder_read_state'
PREFIX = 'source_map_objectives_texture_holder_read_state'
TESTS = ['test_c08_texture_holder_read_registration', 'test_all_c08_texture_holder_read_input_evidence_is_exact', 'test_texture_holder_read_state', 'test_reference_graph_and_actual_c08_texture_holder_read']
SLICE_SOURCES = ['core/src/mindustry/game/MapObjectives.java']
EXACT_EXPRS = ['        @Override', '        public void read(Json json, JsonValue jsonData){', '            if(jsonData.has("string")){', '                value = jsonData.get("string").asString();', '            }else if(jsonData.has("content")){', '                value = content.byName(jsonData.get("content").asString());', '            }else if(jsonData.has("building")){', '                value = world.build(jsonData.get("building").asInt());', '            }else{', '                value = "white";']
JAVA_METHOD = 'MapObjectives.TextureHolder.read(Json,JsonValue)'
JAVA_CLASS = 'mindustry.game.MapObjectives.TextureHolder'
DEFERRED = ['MapObjectives.TextureHolder.read(Json,JsonValue) Windows Godot proof -- debt in GOAL.md section 5: the N2842 proof runs headless on Linux here and waits for a Windows Godot run.', 'MapObjectives.TextureHolder.read(Json,JsonValue) FREE-check 6 steps at HEAD 6553a844 (2026-12-18): java_method exact + prefix + shorthand/bare 0-hit, decl+body distinctive lines 0-hit in ledger exact_exprs, registry stem 0-hit, planned files absent, GD symbol 0-hit, N2842 free. No twin; printStats call line owned by N2841 is dependency evidence only, not re-claimed.', 'Frame: descriptor (file/Pixmap/Json) confirmed by main thread at numbering N2842 per precedents N2761/N2801/N2817/N2822/N2831; descriptor values only; no F1-F6, no twin-register.', "Bundled-slice note: the three N2842 methods (DataImagePacker.printStats(PixmapPacker,PixmapPacker), MapObjectives.TextureHolder.read(Json,JsonValue), UnitType.cellColor(Unit)) have their own register scripts merging into the SAME N2842 ledger entry (combined fields joined with '; '); merge idempotent and order preserving.", "MIRROR bundle: bundle java_source contains /type/ (UnitType), so after all three register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'MapObjectives.TextureHolder.read(Json,JsonValue) live side effects are descriptor values only.']

def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'json_data': a('Dictionary', '        public void read(Json json, JsonValue jsonData){', 'Source-backed MapObjectives.TextureHolder.read(Json,JsonValue) input json_data.'),
        'content_result': a('Variant', '                value = content.byName(jsonData.get("content").asString());', 'Source-backed MapObjectives.TextureHolder.read(Json,JsonValue) input content_result.'),
        'building_result': a('Variant', '                value = world.build(jsonData.get("building").asInt());', 'Source-backed MapObjectives.TextureHolder.read(Json,JsonValue) input building_result.')
    }
    method_outputs = {
        'value': a('Dictionary', '                value = "white";', 'Source-backed MapObjectives.TextureHolder.read(Json,JsonValue) output value.'),
        'branch': a('String', '            if(jsonData.has("string")){', 'Source-backed MapObjectives.TextureHolder.read(Json,JsonValue) output branch.'),
        'content_checked': a('bool', '            }else if(jsonData.has("content")){', 'Source-backed MapObjectives.TextureHolder.read(Json,JsonValue) output content_checked.'),
        'building_checked': a('bool', '            }else if(jsonData.has("building")){', 'Source-backed MapObjectives.TextureHolder.read(Json,JsonValue) output building_checked.')
    }
    return method_inputs, method_outputs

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


def verify():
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
    entries = [('N2842', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        all_names.extend(names)
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2842', {})
    source_symbols.upsert_source_slice(GODOT, 'N2842', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), JAVA_CLASS),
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
