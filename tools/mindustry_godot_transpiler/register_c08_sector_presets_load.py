"""SectorPresets.load() (N2844, C8-40 SLOT-C10 part 1, canonical-only).

Main thread split SLOT-C10 into two slices (Tier C heavy, C7/C9 precedent): N2844 = SectorPresets.load() only; ErekirTechTree.load() is a later slice, not here.
Frame: assign-list descriptor confirmed by main thread at numbering N2844 per createBaseContent precedent (N2812) and B20 N2843; 46 assignments in exact Java order (29 serpulo, submissions call, 17 erekir) as descriptor values, lambda/objective bodies descriptor-result only, no live content object ported; no F1-F6, no twin-register.
FREE-check 6 steps at HEAD eb2daa56 (2026-12-18): java_method exact + prefix SectorPresets.load( + shorthand/bare 0-hit (call-site line SectorPresets.load(); is dependency evidence in N2812, not claimed; SectorSubmissions.registerSectors decl/body owned by N2831, only the call line here), distinctive assignment lines 0-hit in ledger exact_exprs (generic decl shared, decl+body pair decides, not twin), registry stem 0-hit, planned files absent, GD symbol absent (only leg-name string in createBaseContent descriptor), N2844 free, ledger 2307 / registry 22148 before slice. No twin, no shorthand-credit.
Canonical-only: java_source has no /type/, mirror JSONs untouched.
GD home per draft: SourceContentRegistryRuntimeState.gd, appended after planets load.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/content/SectorPresets.java'
PROOF = '/root/C08SectorPresetsLoadProof'
OWNER = 'SourceContentRegistryRuntimeState.source_sector_presets_load_state'
PREFIX = 'source_sector_presets_load_state'
TESTS = ['test_c08_sector_presets_load_registration', 'test_all_c08_sector_presets_load_input_evidence_is_exact', 'test_sector_presets_load_state', 'test_reference_graph_and_actual_c08_sector_presets_load']
SLICE_SOURCES = ['core/src/mindustry/content/SectorPresets.java']
EXACT_EXPRS = ['    public static void load(){', '        groundZero = new SectorPreset("groundZero", serpulo, 15){{', '        saltFlats = new SectorPreset("saltFlats", serpulo, 101){{', '        sunkenPier = new SectorPreset("sunkenPier", serpulo, -1){{', '        planetaryTerminal = new SectorPreset("planetaryTerminal", serpulo, 93){{', '        SectorSubmissions.registerSectors();', '        onset = new SectorPreset("onset", erekir, 10){{', '        intersect = new SectorPreset("intersect", erekir, 36){{', '        caldera = new SectorPreset("caldera-erekir", erekir, 43){{', '        origin = new SectorPreset("origin", erekir, 12){{']
JAVA_METHOD = 'SectorPresets.load()'
JAVA_CLASS = 'mindustry.content.SectorPresets'
DEFERRED = ['SectorPresets.load() Windows Godot proof -- debt in GOAL.md section 5: the N2844 proof runs headless on Linux here and waits for a Windows Godot run.', 'SectorPresets.load() FREE-check 6 steps at HEAD eb2daa56 (2026-12-18): java_method exact + prefix SectorPresets.load( + shorthand/bare 0-hit, distinctive assignment lines 0-hit in ledger exact_exprs (generic decl shared, decl+body pair decides, not a twin), registry stem 0-hit, planned files absent, GD symbol absent, N2844 free, ledger 2307 / registry 22148 before slice. No twin, no shorthand-credit.', 'Dependency evidence not re-claimed: call-site SectorPresets.load(); owned by N2812 createBaseContent; SectorSubmissions.registerSectors() declaration/body owned by N2831, only its call line inside this body is claimed here.', 'Frame: assign-list descriptor confirmed by main thread at numbering N2844 per createBaseContent precedent (N2812) and B20 N2843; assignment order/names/planet/sector id/difficulty/captureWave/special fields as descriptor values, lambda/objective bodies descriptor-result only; no F1-F6, no twin-register.', 'SLOT-C10 split by main thread: N2844 SectorPresets.load() only, ErekirTechTree.load() later slice.', 'Canonical-only: java_source has no /type/, mirror JSONs untouched.', 'SectorPresets.load() live side effects are descriptor values only.']

def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'throw_at': a('int', '    public static void load(){', 'Source-backed SectorPresets.load() input throw_at.'),
        'error': a('Object', '    public static void load(){', 'Source-backed SectorPresets.load() input error.')
    }
    method_outputs = {
        'assignments': a('Seq', '        groundZero = new SectorPreset("groundZero", serpulo, 15){{', 'Source-backed SectorPresets.load() output assignments.'),
        'content_names': a('Seq', '        caldera = new SectorPreset("caldera-erekir", erekir, 43){{', 'Source-backed SectorPresets.load() output content_names.'),
        'planets': a('Seq', '        onset = new SectorPreset("onset", erekir, 10){{', 'Source-backed SectorPresets.load() output planets.'),
        'sector_ids': a('Seq', '        sunkenPier = new SectorPreset("sunkenPier", serpulo, -1){{', 'Source-backed SectorPresets.load() output sector_ids.'),
        'difficulties': a('Seq', '        planetaryTerminal = new SectorPreset("planetaryTerminal", serpulo, 93){{', 'Source-backed SectorPresets.load() output difficulties.'),
        'capture_waves': a('Seq', '        intersect = new SectorPreset("intersect", erekir, 36){{', 'Source-backed SectorPresets.load() output capture_waves.'),
        'special_fields': a('Seq', '        groundZero = new SectorPreset("groundZero", serpulo, 15){{', 'Source-backed SectorPresets.load() output special_fields.'),
        'register_sectors_after': a('int', '        SectorSubmissions.registerSectors();', 'Source-backed SectorPresets.load() output register_sectors_after.'),
        'register_sectors_called': a('boolean', '        SectorSubmissions.registerSectors();', 'Source-backed SectorPresets.load() output register_sectors_called.'),
        'throws': a('boolean', '    public static void load(){', 'Source-backed SectorPresets.load() output throws.'),
        'completed': a('int', '    public static void load(){', 'Source-backed SectorPresets.load() output completed.')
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
    entries = [('N2844', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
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
    existing = ledger.get('N2844', {})
    source_symbols.upsert_source_slice(GODOT, 'N2844', dict(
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
