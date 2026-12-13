"""Universe.getLoadout(CoreBlock) register (N2742, bundled).

Universe.getLoadout(CoreBlock) (core/src/mindustry/game/Universe.java) is one of the six bundled methods of N2742
(batch C8-53 slice 2/5, research C8-36 SLOT-B7, Tier B, CANONICAL-ONLY).
Frame: settings-file + loadout list descriptor {name, file}; schematics-null returns the basicShard descriptor before any settings read, find matches the first non-null file name, then first-or-null fallback in Java order.

NOT a twin-register: java_method `Universe.getLoadout(CoreBlock)` is 0-hit in the ledger
(exact, shorthand and raw-type forms) and every distinctive body line is
0-hit as a full exact_expr line, so the decl+body pair is clean; only generic
shared lines exist (braces, try/catch, the save() call via N2695/N2696, the
private save decl via N2739 GameService, Log.err via N2730/N2735). The
registry has 0 `source_universe_get_loadout_state` symbols before this slice. checkLoadout stays
with N2720 and is only delegated to, never re-ported.

Bundled-slice note: this script registers ONLY Universe.getLoadout(CoreBlock). The other
methods of N2742 have their own register scripts and merge into the SAME
N2742 ledger entry (combined java_method / godot_owner / runtime_proof
joined with "; ", the N1800/N1999 precedent); the merge is idempotent and
order preserving, so the scripts run in draft order. CANONICAL-ONLY: no
java_source is under /type/, so NO mirror contract is created in the type
JSONs for this bundle. Stem follows the SourceUniverseState home
convention (source_ prefix, _state suffix), not the bare draft stem.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/Universe.java'
JAVA_CLASS = 'mindustry.game.Universe'
PROOF = '/root/C08UniverseGetLoadoutProof'
OWNER = 'SourceUniverseState.source_universe_get_loadout_state'
PREFIX = 'source_universe_get_loadout_state'
TESTS = ['test_c08_universe_get_loadout_registration', 'test_all_c08_universe_get_loadout_input_evidence_is_exact', 'test_universe_get_loadout_state', 'test_reference_graph_and_actual_c08_universe_get_loadout']
SLICE_SOURCES = ['core/src/mindustry/game/Universe.java']
EXACT_EXPRS = ['    public Schematic getLoadout(CoreBlock core){', '        if(schematics == null) return Loadouts.basicShard;', '        String file = Core.settings.getString("lastloadout-" + core.name, "");', '        Seq<Schematic> all = schematics.getLoadouts(core);', '        Schematic schem = all.find(s -> s.file != null && s.file.nameWithoutExtension().equals(file));', '        return schem == null ? all.any() ? all.first() : null : schem;']
JAVA_METHOD = 'Universe.getLoadout(CoreBlock)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Universe.getLoadout(CoreBlock) Windows Godot proof -- debt in GOAL.md section 5: the N2742 proof runs headless on Linux here and waits for a Windows Godot run.', 'Universe.getLoadout(CoreBlock) is CLEAN, verified at HEAD c2c1bcba: java_method exact/shorthand/raw-type 0-hit in the ledger and every distinctive body line 0-hit as a full exact_expr line; only generic shared lines exist (braces, try/catch, the save() call via N2695/N2696, the private save decl via N2739 GameService, Log.err via N2730/N2735), so the decl+body pair is clean. Registry stem source_universe_get_loadout_state 0-hit before this slice. No twin-register needed.', 'Frame: settings-file + loadout list descriptor {name, file}; schematics-null returns the basicShard descriptor before any settings read, find matches the first non-null file name, then first-or-null fallback in Java order. (research C8-36 SLOT-B7 descriptor-frame).', 'The other methods of the N2742 bundle (Universe.getLoadout(CoreBlock), Universe.setSeconds(float), Universe.save(), Schematics.saveChanges(Schematic), Schematics.add(Schematic), Schematics.remove(Schematic)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Universe.getLoadout(CoreBlock). checkLoadout stays with N2720 and is only delegated to.', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2742.', 'Stem source_universe_get_loadout_state follows the SourceUniverseState home convention (source_ prefix, _state suffix), not the bare draft stem.']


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
        'schematics_null': a('bool', '        if(schematics == null) return Loadouts.basicShard;', 'Precomputed schematics == null flag (tools path).'),
        'core_name': a('String', '        String file = Core.settings.getString("lastloadout-" + core.name, "");', 'Core block name for the settings key.'),
        'settings_file': a('String', '        String file = Core.settings.getString("lastloadout-" + core.name, "");', 'Precomputed settings value, empty when absent.'),
        'loadouts': a('Array', '        Seq<Schematic> all = schematics.getLoadouts(core);', 'Loadout descriptors {name, file} in getLoadouts order.'),
        'basic_shard': a('Dictionary', '        if(schematics == null) return Loadouts.basicShard;', 'Loadouts.basicShard descriptor.'),
    }
    method_outputs = {
        'loadout': a('Variant', '        return schem == null ? all.any() ? all.first() : null : schem;', 'Chosen loadout descriptor, null when none.'),
        'settings_key': a('String', '        String file = Core.settings.getString("lastloadout-" + core.name, "");', 'Settings key read, empty on the null path.'),
        'found': a('bool', '        Schematic schem = all.find(s -> s.file != null && s.file.nameWithoutExtension().equals(file));', 'Whether the find leg matched.'),
        'used_first': a('bool', '        return schem == null ? all.any() ? all.first() : null : schem;', 'Whether the first-element fallback was used.'),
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
        ('N2742', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2742', {})
    source_symbols.upsert_source_slice(GODOT, 'N2742', dict(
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
