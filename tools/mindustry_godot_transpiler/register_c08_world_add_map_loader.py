"""World.addMapLoader(Map, Runnable) register (N2690, bundled).

World.addMapLoader(Map, Runnable) (core/src/mindustry/core/World.java) is one of the eleven bundled
methods of N2690 (batch C8-42, C8-33 SLOT-A3, Tier A, CANONICAL-ONLY).
Frame (draft C8-33 SLOT-A3): custom_map_loaders Dictionary frame, map String token, loader descriptor; ObjectMap.put semantics (overwrite, null value stored).
Loader is registered only, never invoked; input Dictionary never mutated.

NOT a twin-register: java_method `World.addMapLoader(Map, Runnable)` is 0-hit in the ledger and every distinctive body line is 0-hit in ledger exact_exprs, so the decl+body pair is clean. The registry has 0 `source_world_add_map_loader_state` symbols before this slice. No twin-register needed.
Twin boundary: callee World.tile(int,int) / World.tileWorld(float,float) bodies are twins via N918 and are NOT ported here; the frame supplies lookup results.
The class line is decl-share, not a body twin. One slice source
for the method itself: core/src/mindustry/core/World.java.

Bundled-slice note: this script registers ONLY World.addMapLoader(Map, Runnable). The other
ten methods of N2690 (World.tile(int); World.rawTile(int, int); World.build(int, int); World.build(int); World.buildWorld(float, float); World.buildWorld(Position); World.floor(int, int); World.floorWorld(float, float); World.tileBuilding(int, int); World.setGenerating(boolean)) have their own register scripts
and merge into the SAME N2690 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order preserving, so the
scripts run in draft order. CANONICAL-ONLY: no java_source is under
/type/, so NO mirror contract is created in the type
JSONs for this bundle.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/World.java'
PROOF = '/root/C08WorldAddMapLoaderProof'
OWNER = 'SourceWorldState.source_world_add_map_loader_state'
TESTS = ['test_c08_world_add_map_loader_registration', 'test_all_c08_world_add_map_loader_input_evidence_is_exact', 'test_world_add_map_loader_state', 'test_reference_graph_and_actual_c08_world_add_map_loader']
SLICE_SOURCES = ['core/src/mindustry/core/World.java']
EXACT_EXPRS = ['    public void addMapLoader(Map map, Runnable loader){', '        customMapLoaders.put(map, loader);', 'public class World{']
JAVA_METHOD = 'World.addMapLoader(Map, Runnable)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['World.addMapLoader(Map, Runnable) Windows Godot proof -- debt in GOAL.md section 5: the N2690 proof runs headless on Linux here and waits for a Windows Godot run.', 'World.addMapLoader(Map, Runnable) is CLEAN, verified at HEAD 0899ab3e: java_method `World.addMapLoader(Map, Runnable)` is 0-hit in the ledger and every distinctive body line is 0-hit in ledger exact_exprs (generic lines shared with other methods and the class line are decl-share, not twins), so the decl+body pair is clean. The registry has 0 `source_world_add_map_loader_state` symbols before this slice. No twin-register needed.', 'Frame (C8-33 SLOT-A3): custom_map_loaders Dictionary frame, map String token, loader descriptor; ObjectMap.put semantics (overwrite, null value stored).', 'Loader is registered only, never invoked; input Dictionary never mutated.', 'Twin boundary: callee World.tile(int,int) and World.tileWorld(float,float) bodies are twins via N918 and are NOT ported in this slice; the frame supplies the lookup-result tiles dict / precomputed tile coords.', 'The other ten methods of the N2690 bundle (World.tile(int); World.rawTile(int, int); World.build(int, int); World.build(int); World.buildWorld(float, float); World.buildWorld(Position); World.floor(int, int); World.floorWorld(float, float); World.tileBuilding(int, int); World.setGenerating(boolean)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY World.addMapLoader(Map, Runnable).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2690.']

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
        'custom_map_loaders': a('Dictionary', '        customMapLoaders.put(map, loader);', 'The customMapLoaders ObjectMap (World.java:38) as a Dictionary frame; put overwrites an existing key.'),
        'map': a('String', '    public void addMapLoader(Map map, Runnable loader){', 'Map key token (World.java:56).'),
        'loader': a('Variant', '    public void addMapLoader(Map map, Runnable loader){', 'Runnable loader descriptor (World.java:56); registered only, never invoked.'),
    }
    method_outputs = {
        'custom_map_loaders': a('Dictionary', '        customMapLoaders.put(map, loader);', 'New Dictionary with the loader put under the map key (World.java:57); input never mutated.'),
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
        ('N2690', OWNER, 'source_world_add_map_loader', JAVA_FILE, 'mindustry.core.World', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed World.addMapLoader(Map, Runnable) state from World.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed World.addMapLoader(Map, Runnable) state from World.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2690', {})
    source_symbols.upsert_source_slice(GODOT, 'N2690', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.core.World'),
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
