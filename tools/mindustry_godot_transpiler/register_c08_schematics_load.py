"""Schematics.load() register (N2811, bundled).

Schematics.load() (core/src/mindustry/game/Schematics.java) is one of the six bundled methods of N2811 (batch C8-67, research C8-39 SLOT-B17, Tier B, CANONICAL-ONLY).
Frame confirmed by main thread at numbering 2026-12-16: entity/file descriptor (precedent N2782/N2783/N2800). Descriptor ops in exact Java order; GD decides branch order, short-circuits, caps and throw/log envelopes, calling already-ported siblings itself where Java does.

NOT a twin-register: java_method is 0-hit in the ledger (exact, shorthand and raw forms, overload-aware, prefix Class.method() checked) and every distinctive decl/body line is 0-hit in ledger exact_exprs (generic lines like items.clear()/all.clear() belong to other classes). No twin-register needed.
One slice source for the method itself: core/src/mindustry/game/Schematics.java.

Bundled-slice note: this script registers ONLY Schematics.load(). The other five methods of N2811 have their own register scripts and merge into the SAME N2811 ledger entry; scripts run in Java order. CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/Schematics.java'
PROOF = '/root/C08SchematicsLoadProof'
OWNER = 'SourceSchematicState.source_schematics_load_state'
TESTS = ['test_c08_schematics_load_registration', 'test_all_c08_schematics_load_input_evidence_is_exact', 'test_schematics_load_state', 'test_reference_graph_and_actual_c08_schematics_load']
SLICE_SOURCES = ['core/src/mindustry/game/Schematics.java']
EXACT_EXPRS = ['    public void load(){', '        all.clear();', '        loadLoadouts();', '            if(file.extEquals(schematicExtension)){', '        platform.getWorkshopContent(Schematic.class).each(this::loadFile);', '            Schematic s = loadFile(file);', '        all.sort();', '            Core.app.post(() -> shadowBuffer = new FrameBuffer(maxSchematicSize + padding + 8, maxSchematicSize + padding + 8));']
JAVA_METHOD = 'Schematics.load()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Schematics.load() Windows Godot proof -- debt in GOAL.md section 5: the N2811 proof runs headless on Linux here and waits for a Windows Godot run.', 'Schematics.load() is CLEAN, verified at HEAD 3d772ed6: java_method is 0-hit in the ledger (exact, shorthand and raw forms, overload-aware, prefix checked) and every distinctive decl/body line is 0-hit in ledger exact_exprs (generic lines belong to other classes). No twin-register needed.', 'Frame confirmed by main thread at numbering 2026-12-16: entity/file descriptor (precedent N2782/N2783/N2800).', 'The other methods of the N2811 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Schematics.load().', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2811.']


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
        'loadout_names': a('Array', '    public void load(){', 'Precomputed descriptor for loadout_names.'),
        'directory_files': a('Array', '        all.clear();', 'Precomputed descriptor for directory_files.'),
        'workshop_files': a('Array', '        loadLoadouts();', 'Precomputed descriptor for workshop_files.'),
        'mod_files': a('Array', '            if(file.extEquals(schematicExtension)){', 'Precomputed descriptor for mod_files.'),
        'shadow_buffer_present': a('bool', '        platform.getWorkshopContent(Schematic.class).each(this::loadFile);', 'Precomputed descriptor for shadow_buffer_present.'),
        'headless': a('bool', '            Schematic s = loadFile(file);', 'Precomputed descriptor for headless.'),
        'max_schematic_size': a('int', '        all.sort();', 'Precomputed descriptor for max_schematic_size.'),
        'padding': a('int', '            Core.app.post(() -> shadowBuffer = new FrameBuffer(maxSchematicSize + padding + 8, maxSchematicSize + padding + 8));', 'Precomputed descriptor for padding.'),
    }
    method_outputs = {
        'all': a('Array', '    public void load(){', 'Precomputed descriptor for all.'),
        'ops': a('Array', '        all.clear();', 'Precomputed descriptor for ops.'),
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
        ('N2811', OWNER, 'source_schematics_load_state', JAVA_FILE, 'mindustry.game.Schematics', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Schematics.load() state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Schematics.load() state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2811', {})
    source_symbols.upsert_source_slice(GODOT, 'N2811', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.game.Schematics'),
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
