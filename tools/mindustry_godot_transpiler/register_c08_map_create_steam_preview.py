"""Map.createSteamPreview(String) register (N2757, bundled).

Map.createSteamPreview(String) (core/src/mindustry/maps/Map.java) is one of the eleven bundled steam/publish + Sector info + generator hooks methods of N2757 (batch C8-56 slice 2/5, research C8-37 SLOT-A4, Tier A, MIRROR).
Frame: the ternary condition workshop && file.parent().exists() && file.parent().extEquals(".png") is computed in GD from three precomputed bools; the path itself delegates the previewFile sibling (same _v2.png shape) with the effective flag. parent_name_used pins which ternary leg fired.

NOT a twin-register: java_method `Map.createSteamPreview(String)` is 0-hit in the ledger (exact,
shorthand and raw-type forms) and every distinctive body line is 0-hit as a
full exact_expr line (FREE-check at HEAD 1ee73df9), so the decl+body pair is
clean. The registry has 0 `source_map_create_steam_preview` symbols before this slice. No twin-register
needed. Schematic.addSteamID/removeSteamID stay out (twin-risk via Map
N2730). One slice source for the method itself: core/src/mindustry/maps/Map.java.

Bundled-slice note: this script registers ONLY Map.createSteamPreview(String). The other
methods of N2757 (PlanetGenerator.beforeSaveWrite(Sector), SerpuloPlanetGenerator.beforeSaveWrite(Sector), Schematic.createSteamFolder(String), Schematic.createSteamPreview(String), Map.createSteamFolder(String), Map.createSteamPreview(String), Map.prePublish(), LoadedMod.prePublish(), Sector.saveInfo(), Sector.loadInfo(), TantrosPlanetGenerator.addWeather(Sector, Rules)) have their own register scripts
and merge into the SAME N2757 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order preserving, so the
scripts run in draft order. MIRROR: the bundle java_source contains
/type/ (Sector), so after all eleven register scripts run, the merged
contract keyed by the "; "-joined godot_owner of ALL bundle owners is
created manually (upsert_source_api_contract + shard rebuild, slices
shard before contracts shard) -- it does not auto-generate from this
script.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/Map.java'
JAVA_CLASS = 'mindustry.maps.Map'
PROOF = '/root/C08MapCreateSteamPreviewProof'
OWNER = 'SourceMapState.source_map_create_steam_preview_state'
PREFIX = 'source_map_create_steam_preview'
TESTS = ['test_c08_map_create_steam_preview_registration', 'test_all_c08_map_create_steam_preview_input_evidence_is_exact', 'test_map_create_steam_preview_state', 'test_reference_graph_and_actual_c08_map_create_steam_preview']
SLICE_SOURCES = ['core/src/mindustry/maps/Map.java']
EXACT_EXPRS = ['public class Map implements Comparable<Map>, Publishable{', '    public Fi createSteamPreview(String id){', '        return Vars.mapPreviewDirectory.child((workshop && file.parent().exists() && file.parent().extEquals(".png") ? file.parent().name() : file.nameWithoutExtension()) + "_v2.png");', '    }']
JAVA_METHOD = 'Map.createSteamPreview(String)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Map.createSteamPreview(String) Windows Godot proof -- debt in GOAL.md section 5: the N2757 proof runs headless on Linux here and waits for a Windows Godot run.', 'Map.createSteamPreview(String) is CLEAN, verified at HEAD 1ee73df9: java_method exact/shorthand/raw-type 0-hit in the ledger, every distinctive body line 0-hit as a full exact_expr line, registry stem source_map_create_steam_preview 0-hit before this slice. No twin-register needed. Schematic.addSteamID/removeSteamID are NOT in this slot (twin-risk via Map N2730) and are not touched.', 'Frame (C8-37 SLOT-A4): the ternary condition workshop && file.parent().exists() && file.parent().extEquals(".png") is computed in GD from three precomputed bools; the path itself delegates the previewFile sibling (same _v2.png shape) with the effective flag. parent_name_used pins which ternary leg fired. GD returns the result in the Dictionary envelope and never mutates frame inputs. Stem by home convention source_map_create_steam_preview (draft stem map_create_steam_preview), home SourceMapState.gd.', 'The other methods of the N2757 bundle (PlanetGenerator.beforeSaveWrite(Sector), SerpuloPlanetGenerator.beforeSaveWrite(Sector), Schematic.createSteamFolder(String), Schematic.createSteamPreview(String), Map.createSteamFolder(String), Map.createSteamPreview(String), Map.prePublish(), LoadedMod.prePublish(), Sector.saveInfo(), Sector.loadInfo(), TantrosPlanetGenerator.addWeather(Sector, Rules)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Map.createSteamPreview(String).', 'MIRROR: the bundle java_source contains /type/ (Sector), so after all eleven register scripts run, the merged contract keyed by the "; "-joined godot_owner of ALL bundle owners is created manually (upsert_source_api_contract + shard rebuild, slices shard before contracts shard) -- it does not auto-generate from this script.']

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
        'map_preview_directory': a('String', '        return Vars.mapPreviewDirectory.child((workshop && file.parent().exists() && file.parent().extEquals(".png") ? file.parent().name() : file.nameWithoutExtension()) + "_v2.png");', 'Vars.mapPreviewDirectory path precomputed.'),
        'workshop': a('bool', '        return Vars.mapPreviewDirectory.child((workshop && file.parent().exists() && file.parent().extEquals(".png") ? file.parent().name() : file.nameWithoutExtension()) + "_v2.png");', 'Map.workshop flag.'),
        'file_parent_exists': a('bool', '        return Vars.mapPreviewDirectory.child((workshop && file.parent().exists() && file.parent().extEquals(".png") ? file.parent().name() : file.nameWithoutExtension()) + "_v2.png");', 'file.parent().exists() precomputed.'),
        'file_parent_ext_png': a('bool', '        return Vars.mapPreviewDirectory.child((workshop && file.parent().exists() && file.parent().extEquals(".png") ? file.parent().name() : file.nameWithoutExtension()) + "_v2.png");', 'file.parent().extEquals(".png") precomputed.'),
        'file_parent_name': a('String', '        return Vars.mapPreviewDirectory.child((workshop && file.parent().exists() && file.parent().extEquals(".png") ? file.parent().name() : file.nameWithoutExtension()) + "_v2.png");', 'file.parent().name() precomputed.'),
        'file_name_without_extension': a('String', '        return Vars.mapPreviewDirectory.child((workshop && file.parent().exists() && file.parent().extEquals(".png") ? file.parent().name() : file.nameWithoutExtension()) + "_v2.png");', 'file.nameWithoutExtension() precomputed.'),
    }
    method_outputs = {
        'preview': a('String', '        return Vars.mapPreviewDirectory.child((workshop && file.parent().exists() && file.parent().extEquals(".png") ? file.parent().name() : file.nameWithoutExtension()) + "_v2.png");', 'The built preview path (the return value), via the previewFile sibling.'),
        'parent_name_used': a('bool', '        return Vars.mapPreviewDirectory.child((workshop && file.parent().exists() && file.parent().extEquals(".png") ? file.parent().name() : file.nameWithoutExtension()) + "_v2.png");', 'True exactly when the parent-name ternary leg fired.'),
    }
    return method_inputs, method_outputs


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

    entries = [
        ('N2757', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2757', {})
    source_symbols.upsert_source_slice(GODOT, 'N2757', dict(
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
