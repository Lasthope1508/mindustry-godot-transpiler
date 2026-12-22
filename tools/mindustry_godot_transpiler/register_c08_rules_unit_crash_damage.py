"""Rules.unitCrashDamage(Team) register (N2884, bundled).

Rules.unitCrashDamage(Team) is one of the seven methods of N2884 (research C8-43 SLOT-A1, Tier A accessor twin/clean, MIRROR): PayloadSeq.total(); World.conv(float); World.toTile(float); UnitType.supportsEnv(int); UnitType.isBanned(); TeamData.active(); Rules.unitCrashDamage(Team).
Lasthope approved opening the 8 excluded twin groups 2026-12-22. CLEAN (decl + body unowned at FREE-check, claimed as exact_exprs).
FREE-check at HEAD d2640891 (N2883): java_method exact + prefix 0-hit for all seven A1 methods, body literals twin-owned as noted (unitCrashDamage clean), registry source_*_state stems and GD symbols 0-hit, planned files absent, N2884 free, ledger 2347 / registry 23346 / mirror contracts 126 before slice.
Bundled-slice note: seven register scripts merge into the SAME N2884 ledger entry (combined fields joined with '; '); merge idempotent and order preserving. Exact-empty twin methods register after Rules.unitCrashDamage (exact-non-empty) and combined fields are reordered to draft order afterwards.
MIRROR bundle: bundle java_source contains /type/, so after all seven register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.
GD home SourceRulesRuntimeState, Java order within the home file.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/Rules.java'
PROOF = '/root/C08RulesUnitCrashDamageProof'
OWNER = 'SourceRulesRuntimeState.source_rules_unit_crash_damage_state'
PREFIX = 'source_rules_unit_crash_damage_state'
TESTS = ['test_c08_rules_unit_crash_damage_registration', 'test_all_c08_rules_unit_crash_damage_input_evidence_is_exact', 'test_rules_unit_crash_damage_state', 'test_reference_graph_and_actual_c08_rules_unit_crash_damage']
SLICE_SOURCES = ['core/src/mindustry/game/Rules.java']
EXACT_EXPRS = ['    public float unitCrashDamage(Team team){', '        return unitDamage(team) * unitCrashDamageMultiplier * teams.get(team).unitCrashDamageMultiplier;']
JAVA_METHOD = 'Rules.unitCrashDamage(Team)'
JAVA_CLASS = 'mindustry.game.Rules'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Rules.unitCrashDamage(Team) Windows Godot proof -- debt in GOAL.md section 5: the N2884 proof runs headless on Linux here and waits for a Windows Godot run.', 'Clean method: decl + body claimed as exact_exprs; no twin-register needed.', 'Frame/twin-register approved by Lasthope 2026-12-22 (research C8-43 SLOT-A1, Tier A accessor twin/clean x7, MIRROR bundle: java_source contains /type/).', 'Bundled-slice note: the seven N2884 methods (PayloadSeq.total(); World.conv(float); World.toTile(float); UnitType.supportsEnv(int); UnitType.isBanned(); TeamData.active(); Rules.unitCrashDamage(Team)) have their own register scripts merging into the SAME N2884 ledger entry; merge idempotent and order preserving. Exact-empty twin methods register after Rules.unitCrashDamage (exact-non-empty) and combined fields are reordered to draft order afterwards.', "MIRROR bundle: after all seven register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'Semantics: unitDamage(team) callee leg (global * team unitDamageMultiplier) times global then team unitCrashDamageMultiplier, float32 rounding left to right; defaults 1f; no floor.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'rules_state': a('Dictionary', '    public float unitCrashDamage(Team team){', 'Rules descriptor with multipliers and per-team rules.'),
        'team_id': a('int', '        return unitDamage(team) * unitCrashDamageMultiplier * teams.get(team).unitCrashDamageMultiplier;', 'Team whose crash damage multiplier applies.')
    }
    method_outputs = {
        'unit_crash_damage': a('float', '        return unitDamage(team) * unitCrashDamageMultiplier * teams.get(team).unitCrashDamageMultiplier;', 'unitDamage(team) * global * team crash multipliers, float32 left to right.'),
        'unit_damage': a('float', '        return unitDamage(team) * unitCrashDamageMultiplier * teams.get(team).unitCrashDamageMultiplier;', 'The unitDamage(team) callee leg.')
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
    entries = [
        ('N2884', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2884', {})
    source_symbols.upsert_source_slice(GODOT, 'N2884', dict(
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
