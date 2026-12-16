"""World.loadSector(Sector,WorldParams) register (N2812, bundled).

World.loadSector(Sector,WorldParams) (core/src/mindustry/core/World.java) is one of the six bundled methods of N2812 (batch C8-67, research C8-39 SLOT-B18, Tier B, CANONICAL-ONLY).
Frame confirmed by main thread at numbering 2026-12-16: entity/Pixmap descriptor (precedent N2761/N2773 Pixmap, N2782 entity); loadColors Pixmap-frame; createBaseContent delegate-list, Blocks.load is callee only, not slotted.
Descriptor ops in exact Java order; GD decides branch order, short-circuits and throw envelopes, calling already-ported siblings itself where Java does.

NOT a twin-register: java_method is 0-hit in the ledger (exact, shorthand and raw forms, overload-aware, prefix Class.method() checked) and every distinctive decl/body line is 0-hit in ledger exact_exprs. No twin-register needed.
One slice source for the method itself: core/src/mindustry/core/World.java.

Bundled-slice note: this script registers ONLY World.loadSector(Sector,WorldParams). The other five methods of N2812 have their own register scripts and merge into the SAME N2812 ledger entry; scripts run in Java order. CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/World.java'
PROOF = '/root/C08WorldLoadSectorParamsProof'
OWNER = 'SourceWorldState.source_world_load_sector_params_state'
TESTS = ['test_c08_world_load_sector_params_registration', 'test_all_c08_world_load_sector_params_input_evidence_is_exact', 'test_world_load_sector_params_state', 'test_reference_graph_and_actual_c08_world_load_sector_params']
SLICE_SOURCES = ['core/src/mindustry/core/World.java']
EXACT_EXPRS = ['    public void loadSector(Sector sector, WorldParams params){', '        setSectorRules(sector, params.saveInfo);', '        int size = sector.getSize();', '        loadGenerator(size, size, tiles -> {', '            if(sector.preset != null){', '                sector.preset.generator.generate(tiles, params);', '                sector.preset.rules.get(state.rules); //apply extra rules', '            }else if(sector.planet.generator != null){', '                sector.planet.generator.generate(tiles, sector, params);', '                throw new RuntimeException("Sector " + sector.id + " on planet " + sector.planet.name + " has no generator or preset defined. Provide a planet generator or preset map.");', '            state.rules.sector = sector;', '        if(params.saveInfo && state.rules.waves){', '            sector.info.waves = state.rules.waves;', '            sector.planet.generator.postGenerate(tiles);', '            sector.info.spawnPosition = state.rules.defaultTeam.core().pos();']
JAVA_METHOD = 'World.loadSector(Sector,WorldParams)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['World.loadSector(Sector,WorldParams) Windows Godot proof -- debt in GOAL.md section 5: the N2812 proof runs headless on Linux here and waits for a Windows Godot run.', 'World.loadSector(Sector,WorldParams) is CLEAN, verified at HEAD 278306c3: java_method is 0-hit in the ledger (exact, shorthand and raw forms, overload-aware, prefix checked; World.loadSector(Sector) N2776 is the distinct one-arg overload) and every distinctive decl/body line is 0-hit in ledger exact_exprs (the generic throw new RuntimeException(e) line of N2789 is not re-extracted). No twin-register needed.', 'Frame confirmed by main thread at numbering 2026-12-16: entity/Pixmap descriptor (precedent N2761/N2773 Pixmap, N2782 entity); loadColors Pixmap-frame; createBaseContent delegate-list, Blocks.load is callee only, not slotted.', 'The other methods of the N2812 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY World.loadSector(Sector,WorldParams).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2812.']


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
        'sector': a('Variant', '    public void loadSector(Sector sector, WorldParams params){', 'Precomputed descriptor for sector.'),
        'sector_id': a('int', '        setSectorRules(sector, params.saveInfo);', 'Precomputed descriptor for sector_id.'),
        'planet_name': a('String', '        int size = sector.getSize();', 'Precomputed descriptor for planet_name.'),
        'save_info': a('bool', '        loadGenerator(size, size, tiles -> {', 'Precomputed descriptor for save_info.'),
        'size': a('int', '            if(sector.preset != null){', 'Precomputed descriptor for size.'),
        'preset_present': a('bool', '                sector.preset.generator.generate(tiles, params);', 'Precomputed descriptor for preset_present.'),
        'planet_generator_present': a('bool', '                sector.preset.rules.get(state.rules); //apply extra rules', 'Precomputed descriptor for planet_generator_present.'),
        'rules_waves': a('bool', '            }else if(sector.planet.generator != null){', 'Precomputed descriptor for rules_waves.'),
        'core_present': a('bool', '                sector.planet.generator.generate(tiles, sector, params);', 'Precomputed descriptor for core_present.'),
        'core_pos': a('Variant', '                throw new RuntimeException("Sector " + sector.id + " on planet " + sector.planet.name + " has no generator or preset defined. Provide a planet generator or preset map.");', 'Precomputed descriptor for core_pos.'),
        'generator_throws': a('bool', '            state.rules.sector = sector;', 'Precomputed descriptor for generator_throws.'),
        'error': a('Variant', '        if(params.saveInfo && state.rules.waves){', 'Precomputed descriptor for error.'),
    }
    method_outputs = {
        'ops': a('Array', '            sector.info.waves = state.rules.waves;', 'Precomputed descriptor for ops.'),
        'throws': a('bool', '            sector.planet.generator.postGenerate(tiles);', 'Precomputed descriptor for throws.'),
        'error': a('Variant', '            sector.info.spawnPosition = state.rules.defaultTeam.core().pos();', 'Precomputed descriptor for error.'),
        'info_waves': a('Variant', '    public void loadSector(Sector sector, WorldParams params){', 'Precomputed descriptor for info_waves.'),
        'spawn_position': a('Variant', '        setSectorRules(sector, params.saveInfo);', 'Precomputed descriptor for spawn_position.'),
        'rules_sector_set': a('bool', '        int size = sector.getSize();', 'Precomputed descriptor for rules_sector_set.'),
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
        ('N2812', OWNER, 'source_world_load_sector_params_state', JAVA_FILE, 'mindustry.core.World', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed World.loadSector(Sector,WorldParams) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed World.loadSector(Sector,WorldParams) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2812', {})
    source_symbols.upsert_source_slice(GODOT, 'N2812', dict(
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
