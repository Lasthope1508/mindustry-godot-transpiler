"""SpawnGroup.createUnit(Team, float, float, float, int, Cons<Unit>) (N2826, bundled).

SpawnGroup.createUnit(Team, float, float, float, int, Cons<Unit>) is one of the six methods of
N2826 (research C8-40 SLOT-B9, Tier B,
canonical-only -- no /type/ source in this
bundle, nothing mirrors into the type JSONs).

Frame: stream/entity-descriptor confirmed by main thread at numbering N2826 (stream/entity precedent); rotated (F6) not ported, rotate delegates to rotated descriptor results; no F1-F6, no twin-register.

FREE-check 6 steps at HEAD 68b464b4 (2026-12-17): java_method full-form + prefix + bare shorthand 0-hit (only overload siblings Schematics.read(Fi) N2825 / Schematics.write(Schematic, Fi) N2776), decl+body distinctive lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2826 free. No twin.

Bundled-slice note: the six N2826 methods (Schematics.create(int, int, int, int), Schematics.read(InputStream), Schematics.write(Schematic, OutputStream), Schematics.rotate(Schematic, int), SpawnGroup.createUnit(Team, float, float, float, int, Cons<Unit>), SpawnGroup.createUnit(Team, int)) have their own register scripts merging into the SAME N2826 ledger entry (combined fields joined with '; ', N1800/N2585 precedent); merge idempotent and order preserving.

GD home deviation: SpawnGroup methods live in SourceWaveSpawnRuntimeState.gd (existing SpawnGroup home, stem wins over draft SourceWavesState); Schematics methods in SourceSchematicState.gd, Java order around siblings. Canonical-only: no /type/ source, no mirror.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/SpawnGroup.java'
PROOF = '/root/C08SpawnGroupCreateUnitProof'
OWNER = 'SourceWaveSpawnRuntimeState.source_spawn_group_create_unit_state'
PREFIX = 'source_spawn_group_create_unit_state'
TESTS = ['test_c08_spawn_group_create_unit_registration', 'test_all_c08_spawn_group_create_unit_input_evidence_is_exact', 'test_spawn_group_create_unit_state', 'test_reference_graph_and_actual_c08_spawn_group_create_unit']
SLICE_SOURCES = ['core/src/mindustry/game/SpawnGroup.java']
EXACT_EXPRS = ['    public Unit createUnit(Team team, float x, float y, float rotation, int wave, Cons<Unit> cons){', '        Unit unit = type.spawn(team, x, y, rotation, cons);', '        if(effect != null){', '            unit.apply(effect, 999999f);', '        if(items != null){', '            unit.addItem(items.item, items.amount);', '        unit.shield = getShield(wave);', '        if(payloads != null && unit instanceof Payloadc pay){', '                if(type == null) continue;', '                Unit payload = type.create(unit.team);', '                pay.pickup(payload);', '        return unit;']
JAVA_METHOD = 'SpawnGroup.createUnit(Team, float, float, float, int, Cons<Unit>)'
JAVA_CLASS = 'mindustry.game.SpawnGroup'
DEFERRED = ['SpawnGroup.createUnit(Team, float, float, float, int, Cons<Unit>) Windows Godot proof -- debt in GOAL.md section 5: the N2826 proof runs headless on Linux here and waits for a Windows Godot run.', 'SpawnGroup.createUnit(Team, float, float, float, int, Cons<Unit>) FREE-check 6 steps at HEAD 68b464b4 (2026-12-17): java_method full-form + prefix + bare shorthand 0-hit (only overload siblings Schematics.read(Fi) N2825 / Schematics.write(Schematic, Fi) N2776), decl+body distinctive lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2826 free. No twin.', 'Frame (research C8-40 SLOT-B9): stream/entity-descriptor confirmed by main thread at numbering N2826 (stream/entity precedent); rotated (F6) not ported, rotate delegates to rotated descriptor results; no F1-F6, no twin-register.', "Bundled-slice note: the six N2826 methods (Schematics.create(int, int, int, int), Schematics.read(InputStream), Schematics.write(Schematic, OutputStream), Schematics.rotate(Schematic, int), SpawnGroup.createUnit(Team, float, float, float, int, Cons<Unit>), SpawnGroup.createUnit(Team, int)) have their own register scripts merging into the SAME N2826 ledger entry (combined fields joined with '; ', N1800/N2585 precedent); merge idempotent and order preserving.", 'GD home deviation: SpawnGroup methods live in SourceWaveSpawnRuntimeState.gd (existing SpawnGroup home, stem wins over draft SourceWavesState); Schematics methods in SourceSchematicState.gd, Java order around siblings. Canonical-only: no /type/ source, no mirror.', 'SpawnGroup.createUnit(Team, float, float, float, int, Cons<Unit>) live side effects are descriptor ops only; no live schematic/world/unit object is ported.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'group': a('Dictionary', '    public Unit createUnit(Team team, float x, float y, float rotation, int wave, Cons<Unit> cons){', 'Source-backed SpawnGroup.createUnit(Team, float, float, float, int, Cons<Unit>) input group.'),
        'team': a('Variant', '    public Unit createUnit(Team team, float x, float y, float rotation, int wave, Cons<Unit> cons){', 'Source-backed SpawnGroup.createUnit(Team, float, float, float, int, Cons<Unit>) input team.'),
        'x': a('float', '    public Unit createUnit(Team team, float x, float y, float rotation, int wave, Cons<Unit> cons){', 'Source-backed SpawnGroup.createUnit(Team, float, float, float, int, Cons<Unit>) input x.'),
        'y': a('float', '    public Unit createUnit(Team team, float x, float y, float rotation, int wave, Cons<Unit> cons){', 'Source-backed SpawnGroup.createUnit(Team, float, float, float, int, Cons<Unit>) input y.'),
        'rotation': a('float', '    public Unit createUnit(Team team, float x, float y, float rotation, int wave, Cons<Unit> cons){', 'Source-backed SpawnGroup.createUnit(Team, float, float, float, int, Cons<Unit>) input rotation.'),
        'wave': a('int', '    public Unit createUnit(Team team, float x, float y, float rotation, int wave, Cons<Unit> cons){', 'Source-backed SpawnGroup.createUnit(Team, float, float, float, int, Cons<Unit>) input wave.'),
        'cons': a('Variant', '    public Unit createUnit(Team team, float x, float y, float rotation, int wave, Cons<Unit> cons){', 'Source-backed SpawnGroup.createUnit(Team, float, float, float, int, Cons<Unit>) input cons.'),
        'unit': a('Dictionary', '        Unit unit = type.spawn(team, x, y, rotation, cons);', 'Source-backed SpawnGroup.createUnit(Team, float, float, float, int, Cons<Unit>) input unit.'),
        'payload_units': a('Array', '                Unit payload = type.create(unit.team);', 'Source-backed SpawnGroup.createUnit(Team, float, float, float, int, Cons<Unit>) input payload_units.'),
    }
    method_outputs = {
        'unit': a('Dictionary', '        return unit;', 'Source-backed SpawnGroup.createUnit(Team, float, float, float, int, Cons<Unit>) output unit.'),
        'ops': a('Array', '        Unit unit = type.spawn(team, x, y, rotation, cons);', 'Source-backed SpawnGroup.createUnit(Team, float, float, float, int, Cons<Unit>) output ops.'),
        'shield': a('float', '        unit.shield = getShield(wave);', 'Source-backed SpawnGroup.createUnit(Team, float, float, float, int, Cons<Unit>) output shield.'),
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
    entries = [('N2826', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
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
    existing = ledger.get('N2826', {})
    source_symbols.upsert_source_slice(GODOT, 'N2826', dict(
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
