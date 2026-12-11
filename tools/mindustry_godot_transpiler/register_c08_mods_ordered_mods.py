"""Register Mods.orderedMods() (N2679, bundled).

Mods.orderedMods() (Mods.java:598-608) is one of the six bundled
methods of N2679 (batch C8-40, C8-32 SLOT-B9, Tier B, CANONICAL-ONLY):
    public Seq<LoadedMod> orderedMods(){
        //update cache if it's "dirty"/empty
        if(lastOrderedMods == null){
            //only enabled mods participate; this state is resolved in load()
            Seq<LoadedMod> enabled = mods.select(LoadedMod::enabled);

            var mapping = enabled.asMap(m -> m.meta.internalName);
            lastOrderedMods = resolveDependencies(enabled.map(m -> m.meta)).orderedKeys().map(mapping::get);
        }
        return lastOrderedMods;
    }
on `public class Mods implements Loadable{`
(Mods.java). Frame (draft C8-32 SLOT-B9): last_ordered_mods is the precomputed lastOrderedMods cache (an Array of mod name Strings, or null when dirty); mods is the precomputed mod list -- each entry a Dictionary {name, internal_name, enabled, dependencies, soft_dependencies} with meta fields flattened (the N2665 resolveDependencies meta shape); keys is the precomputed top-level key order and settings_enabled the settings bools map, both passed through to the already-ported N2665 resolveDependencies GD function, which GD calls directly (call-line only, not re-registered). GD does the enabled select, the internal-name mapping and the orderedKeys map itself; a mod is represented by its name String (the locateMod precedent). The live Mods, LoadedMod and ModMeta are never carried into the frame.

NOT a twin-register: java_method `Mods.orderedMods()` is 0-hit in the ledger and every distinctive body line is 0-hit in ledger exact_exprs, so the decl+body pair is clean. The registry has 0 `source_mods_ordered_mods_state` symbols before this slice. No twin-register needed.
The class line is decl-share, not a body twin. One slice source
for the method itself: core/src/mindustry/mod/Mods.java.

Bundled-slice note: this script registers ONLY Mods.orderedMods(). The other
five methods of N2679 (Maps.getNextMap(Gamemode, Map), NetServer.isWaitingForPlayers(), DataAsset.setHash(byte[]), DataAsset.setPath(String), Renderer.clampScale()) have their own register scripts
and merge into the SAME N2679 ledger entry (combined java_method /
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
JAVA_FILE = 'core/src/mindustry/mod/Mods.java'
PROOF = '/root/C08ModsOrderedModsProof'
OWNER = 'SourceModsState.source_mods_ordered_mods_state'
TESTS = ['test_c08_mods_ordered_mods_registration', 'test_all_c08_mods_ordered_mods_input_evidence_is_exact', 'test_mods_ordered_mods_state', 'test_reference_graph_and_actual_c08_mods_ordered_mods']
SLICE_SOURCES = ['core/src/mindustry/mod/Mods.java']
EXACT_EXPRS = ['    public Seq<LoadedMod> orderedMods(){', '        if(lastOrderedMods == null){', '            Seq<LoadedMod> enabled = mods.select(LoadedMod::enabled);', '            var mapping = enabled.asMap(m -> m.meta.internalName);', '            lastOrderedMods = resolveDependencies(enabled.map(m -> m.meta)).orderedKeys().map(mapping::get);', '        return lastOrderedMods;', 'public class Mods implements Loadable{']
JAVA_METHOD = 'Mods.orderedMods()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Mods.orderedMods() Windows Godot proof -- debt in GOAL.md section 5: the N2679 proof runs headless on Linux here and waits for a Windows Godot run.', 'Mods.orderedMods() is CLEAN, verified at HEAD 6ead9a88: java_method `Mods.orderedMods()` is 0-hit in the ledger and every distinctive body line is 0-hit in ledger exact_exprs, so the decl+body pair is clean. The registry has 0 `source_mods_ordered_mods_state` symbols before this slice. No twin-register needed.', 'Frame (C8-32 SLOT-B9): last_ordered_mods is the precomputed lastOrderedMods cache (an Array of mod name Strings, or null when dirty); mods is the precomputed mod list -- each entry a Dictionary {name, internal_name, enabled, dependencies, soft_dependencies} with meta fields flattened (the N2665 resolveDependencies meta shape); keys is the precomputed top-level key order and settings_enabled the settings bools map, both passed through to the already-ported N2665 resolveDependencies GD function, which GD calls directly (call-line only, not re-registered). GD does the enabled select, the internal-name mapping and the orderedKeys map itself; a mod is represented by its name String (the locateMod precedent). The live Mods, LoadedMod and ModMeta are never carried into the frame.', 'Mods.orderedMods cache is null-checked, not emptiness-checked -- a cached empty Array is a hit and mods are not re-resolved; orderedKeys includes invalid entries, so a mod with a missing dependency still appears in the output. The proof pins both.', 'The other five methods of the N2679 bundle (Maps.getNextMap(Gamemode, Map), NetServer.isWaitingForPlayers(), DataAsset.setHash(byte[]), DataAsset.setPath(String), Renderer.clampScale()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Mods.orderedMods().', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2679.']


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
        'last_ordered_mods': a('Variant', '        if(lastOrderedMods == null){', 'The precomputed lastOrderedMods cache (Mods.java:600): an Array of mod name Strings, or null when the cache is dirty.'),
        'mods': a('Array', '            Seq<LoadedMod> enabled = mods.select(LoadedMod::enabled);', 'The precomputed mod list (Mods.java:602): each entry a Dictionary {name, internal_name, enabled, dependencies, soft_dependencies} with meta fields flattened.'),
        'keys': a('Array', '            lastOrderedMods = resolveDependencies(enabled.map(m -> m.meta)).orderedKeys().map(mapping::get);', 'The precomputed top-level key order passed through to the N2665 resolveDependencies frame (arc ObjectMap hash order, supplied by the caller).'),
        'settings_enabled': a('Dictionary', '            lastOrderedMods = resolveDependencies(enabled.map(m -> m.meta)).orderedKeys().map(mapping::get);', 'The precomputed settings bools map passed through to the N2665 resolveDependencies frame.'),
    }
    method_outputs = {
        'ordered_mods': a('Array', '        return lastOrderedMods;', 'The ordered mod name Strings (Mods.java:598-608): enabled mods in dependency order, invalid entries included.'),
        'last_ordered_mods': a('Array', '            lastOrderedMods = resolveDependencies(enabled.map(m -> m.meta)).orderedKeys().map(mapping::get);', 'The lastOrderedMods cache after the call (Mods.java:605): the same list that is returned.'),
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
        ('N2679', OWNER, 'source_mods_ordered_mods', JAVA_FILE, 'mindustry.mod.Mods', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Mods.orderedMods() state from Mods.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Mods.orderedMods() state from Mods.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2679', {})
    source_symbols.upsert_source_slice(GODOT, 'N2679', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.mod.Mods'),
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
