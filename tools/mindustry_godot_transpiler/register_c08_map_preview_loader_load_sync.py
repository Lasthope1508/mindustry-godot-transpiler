"""MapPreviewLoader.loadSync(AssetManager, String, Fi, TextureParameter) (N2774, bundled).

MapPreviewLoader.loadSync(AssetManager, String, Fi, TextureParameter) is one of the twelve Universe update +
asset-loader/dispose delegate methods of N2774
(research C8-38 SLOT-A1, Tier A, canonical-only --
no /type/ source in this bundle, nothing mirrors
into the type JSONs).

Frame: super result precomputed; nested catch chain mirrored exactly -- super, else Log.err + Texture(file), else Log.err + error.png descriptor verbatim.

GD home: stem convention -- universe_* in SourceUniverseState.gd, save_preview_loader_* in SourceSaveIOState.gd, map_preview_loader_* in SourceMapsState.gd, data_asset_cache_* in SourceDataAssetState.gd, scripts_* in SourceScriptsState.gd, mods_*/loaded_mod_* in SourceModsState.gd, schematics_* in SourceSchematicState.gd, control_* in SourceGameHeadlessState.gd; inserted in
Java order around existing siblings.
Canonical-only, no mirror.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD 532b8ef1 (2026-12-14) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator), the
decl+body pair 0-hit in every slice's exact_exprs,
the registry has 0 `source_map_preview_loader_load_sync_state` symbols,
planned files absent, and the GD symbol 0-hit
before this slice.

Bundled-slice note: this script registers ONLY
MapPreviewLoader.loadSync(AssetManager, String, Fi, TextureParameter). The other eleven methods of the
bundle have their own register scripts and merge
into the SAME N2774 ledger entry (combined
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
JAVA_FILE = 'core/src/mindustry/maps/MapPreviewLoader.java'
PROOF = '/root/C08MapPreviewLoaderLoadSyncProof'
OWNER = 'SourceMapsState.source_map_preview_loader_load_sync_state'
TESTS = ['test_c08_map_preview_loader_load_sync_registration', 'test_all_c08_map_preview_loader_load_sync_input_evidence_is_exact', 'test_map_preview_loader_load_sync_state', 'test_reference_graph_and_actual_c08_map_preview_loader_load_sync']
SLICE_SOURCES = [
    'core/src/mindustry/maps/MapPreviewLoader.java',
]
EXACT_EXPRS = ['    public Texture loadSync(AssetManager manager, String fileName, Fi file, TextureParameter parameter){', '            return super.loadSync(manager, fileName, file, parameter);', '        }catch(Throwable e){', '            Log.err(e);', '                return new Texture(file);', '            }catch(Throwable e2){', '                Log.err(e2);', '                return new Texture("sprites/error.png");']
JAVA_METHOD = 'MapPreviewLoader.loadSync(AssetManager, String, Fi, TextureParameter)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 6 entries.
DEFERRED = ['MapPreviewLoader.loadSync(AssetManager, String, Fi, TextureParameter) Windows Godot proof -- debt in GOAL.md section 5: the N2774 proof runs headless on Linux here and waits for a Windows Godot run.', 'MapPreviewLoader.loadSync(AssetManager, String, Fi, TextureParameter) is CLEAN, verified FREE-check 6 steps at HEAD 532b8ef1 (2026-12-14): java_method 0-hit (whitespace-normalized, `(` terminator, shorthand forms checked), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_map_preview_loader_load_sync_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame (research C8-38 SLOT-A1): super result precomputed; nested catch chain mirrored exactly -- super, else Log.err + Texture(file), else Log.err + error.png descriptor verbatim.', "Bundled-slice note: this script registers ONLY MapPreviewLoader.loadSync(AssetManager, String, Fi, TextureParameter). The twelve methods of the N2774 bundle (Universe.updateGlobal(), Universe.updatePlanet(Planet), Universe.updateLaunchResources(ItemSeq), SavePreviewLoader.loadAsync(AssetManager, String, Fi, TextureParameter), MapPreviewLoader.loadAsync(AssetManager, String, Fi, TextureParameter), MapPreviewLoader.loadSync(AssetManager, String, Fi, TextureParameter), DataAssetCache.load(), Scripts.dispose(), Mods.loadSync(), Mods.LoadedMod.dispose(), Schematics.loadSync(), Control.loadSync()) have their own register scripts and merge into the SAME N2774 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- universe_* in SourceUniverseState.gd, save_preview_loader_* in SourceSaveIOState.gd, map_preview_loader_* in SourceMapsState.gd, data_asset_cache_* in SourceDataAssetState.gd, scripts_* in SourceScriptsState.gd, mods_*/loaded_mod_* in SourceModsState.gd, schematics_* in SourceSchematicState.gd, control_* in SourceGameHeadlessState.gd; functions inserted in Java order around existing siblings. Canonical-only: no /type/ source in this bundle, no mirror.', 'MapPreviewLoader.loadSync(AssetManager, String, Fi, TextureParameter) live side effects are descriptor ops only; no live Universe/loader/cache/mods/schematics/control object is ported.']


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
        'manager': a('Variant', '    public Texture loadSync(AssetManager manager, String fileName, Fi file, TextureParameter parameter){', 'AssetManager token passed to super.'),
        'file_name': a('String', '    public Texture loadSync(AssetManager manager, String fileName, Fi file, TextureParameter parameter){', 'fileName passed to super verbatim.'),
        'file': a('Variant', '                return new Texture(file);', 'File token for the fallback Texture(file).'),
        'parameter': a('Variant', '    public Texture loadSync(AssetManager manager, String fileName, Fi file, TextureParameter parameter){', 'TextureParameter token passed to super.'),
        'super_result': a('Variant', '            return super.loadSync(manager, fileName, file, parameter);', 'super.loadSync callee-result texture descriptor.'),
        'super_throws': a('bool', '        }catch(Throwable e){', 'super.loadSync throws flag.'),
        'error': a('Variant', '            Log.err(e);', 'First caught throwable token.'),
        'file_result': a('Variant', '                return new Texture(file);', 'new Texture(file) callee-result descriptor.'),
        'file_throws': a('bool', '            }catch(Throwable e2){', 'new Texture(file) throws flag.'),
        'error2': a('Variant', '                Log.err(e2);', 'Second caught throwable token.'),
    }
    method_outputs = {
        'texture': a('Variant', '                return new Texture("sprites/error.png");', 'Returned texture descriptor: super, file, or error-path descriptor.'),
        'source': a('String', '                return new Texture("sprites/error.png");', 'Which branch returned: super, file, or error.'),
        'ops': a('Array', '                Log.err(e2);', 'Descriptor ops in Java order across both catches.'),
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
        ('N2774', OWNER, 'source_map_preview_loader_load_sync_state', JAVA_FILE, 'mindustry.maps.MapPreviewLoader', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed MapPreviewLoader.loadSync(AssetManager, String, Fi, TextureParameter) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed MapPreviewLoader.loadSync(AssetManager, String, Fi, TextureParameter) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2774', {})
    source_symbols.upsert_source_slice(GODOT, 'N2774', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.MapPreviewLoader'),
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
