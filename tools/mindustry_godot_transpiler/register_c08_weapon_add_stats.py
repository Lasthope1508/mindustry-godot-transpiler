"""Weapon.addStats(UnitType,Table) register (N2917, C8-50 SLOT-B1, MIRROR bundle). Presentation-descriptor frame (main-thread confirmed precedent): Table row/add and Stat localized are ops and callee-results, the ammo display is an op. Two independent blocks: inaccuracy strictly positive shows the truncating int cast, the reload guard short-circuits alwaysContinuous then reload then bullet.killShooter, the rate text is arc Strings.autoFixed truncation at two decimals with precision 0/1/2, and the ammo display always runs with the unit packed even when null. FREE-check at HEAD b3629b5a: java_method exact/prefix/bare 0-hit for all five B1 methods (prefix anchored at entry start), characteristic body literals and declarations 0-hit in exact_exprs, registry stems and GD symbols 0-hit, planned files absent, N2917 free in ledger/GOAL/registry, ledger 2380 / registry 24507 before slice. MIRROR bundle: bundle java_source contains /type/, so after all five register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Weapon.java'
PROOF = '/root/C08WeaponAddStatsProof'
OWNER = 'SourceWeaponsCoreState.source_weapon_add_stats_state'
PREFIX = 'source_weapon_add_stats_state'
TESTS = ['test_c08_weapon_add_stats_registration', 'test_all_c08_weapon_add_stats_input_evidence_is_exact', 'test_weapon_add_stats_state', 'test_reference_graph_and_actual_c08_weapon_add_stats']
SLICE_SOURCES = ['core/src/mindustry/type/Weapon.java']
EXACT_EXPRS = ['    public void addStats(UnitType u, Table t){', '        if(inaccuracy > 0){', '            t.add("[lightgray]" + Stat.inaccuracy.localized() + ": [white]" + (int)inaccuracy + " " + StatUnit.degrees.localized());', '        if(!alwaysContinuous && reload > 0 && !bullet.killShooter){', '            t.add("[lightgray]" + Stat.reload.localized() + ": " + (mirror ? "2x " : "") + "[white]" + Strings.autoFixed(60f / reload * shoot.shots, 2) + " " + StatUnit.perSecond.localized());', '        StatValues.ammo(ObjectMap.of(u, bullet)).display(t);']
JAVA_METHOD = 'Weapon.addStats(UnitType,Table)'
JAVA_CLASS = 'mindustry.type.Weapon'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Weapon.addStats(UnitType,Table) Windows Godot proof -- debt in GOAL.md section 5: the N2917 proof runs headless on Linux here and waits for a Windows Godot run.', 'Presentation-descriptor frame (main-thread confirmed precedent): Table ops, localized callee-results, ammo display op; owned generic lines not re-claimed: the two row calls and closing braces.', 'Semantics: inaccuracy 0.5 passes the guard and shows 0; alwaysContinuous true never reads bullet; bullet null throws at the guard after the inaccuracy block; shoot null throws after the reload row; mirror prefixes 2x; autoFixed truncates (8.5714 to 8.57) and picks precision 0, 1 or 2; ammo display runs even when both blocks skip, unit null packed.', 'Bundled-slice note: the five N2917 methods (Weapon.addStats(UnitType,Table); Weapon.flip(); Weapon.copy(); Weapon.load(); Weapon.toString()) have their own register scripts merging into the SAME N2917 ledger entry; merge idempotent and order preserving, registered in bundle order.', "MIRROR bundle: bundle java_source contains /type/, so after all five register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'FREE-check at HEAD b3629b5a: java_method exact/prefix/bare 0-hit for all five B1 methods (prefix anchored at entry start), characteristic body literals and declarations 0-hit in exact_exprs, registry stems and GD symbols 0-hit, planned files absent, N2917 free in ledger/GOAL/registry, ledger 2380 / registry 24507 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'unit_type': a('Variant', '    public void addStats(UnitType u, Table t){', 'UnitType argument token or null; packed into the ammo map verbatim.'),
        'table_null': a('bool', '    public void addStats(UnitType u, Table t){', 'True for a null table, which throws at the first row call.'),
        'inaccuracy': a('float', '        if(inaccuracy > 0){', 'Weapon inaccuracy field; the block runs only when strictly positive.'),
        'stat_inaccuracy_localized': a('Variant', '            t.add("[lightgray]" + Stat.inaccuracy.localized() + ": [white]" + (int)inaccuracy + " " + StatUnit.degrees.localized());', 'Stat.inaccuracy localized callee result, null stringifies in the concat.'),
        'stat_degrees_localized': a('Variant', '            t.add("[lightgray]" + Stat.inaccuracy.localized() + ": [white]" + (int)inaccuracy + " " + StatUnit.degrees.localized());', 'StatUnit.degrees localized callee result.'),
        'always_continuous': a('bool', '        if(!alwaysContinuous && reload > 0 && !bullet.killShooter){', 'Always-continuous flag; true short-circuits the reload guard before bullet is read.'),
        'reload': a('float', '        if(!alwaysContinuous && reload > 0 && !bullet.killShooter){', 'Weapon reload field; the block runs only when strictly positive.'),
        'bullet': a('Variant', '        if(!alwaysContinuous && reload > 0 && !bullet.killShooter){', 'Bullet token or null; null throws at killShooter when the guard reaches it, and packs into the ammo map.'),
        'bullet_kill_shooter': a('Variant', '        if(!alwaysContinuous && reload > 0 && !bullet.killShooter){', 'bullet.killShooter flag read only after the first two guard legs pass.'),
        'stat_reload_localized': a('Variant', '            t.add("[lightgray]" + Stat.reload.localized() + ": " + (mirror ? "2x " : "") + "[white]" + Strings.autoFixed(60f / reload * shoot.shots, 2) + " " + StatUnit.perSecond.localized());', 'Stat.reload localized callee result.'),
        'mirror': a('bool', '            t.add("[lightgray]" + Stat.reload.localized() + ": " + (mirror ? "2x " : "") + "[white]" + Strings.autoFixed(60f / reload * shoot.shots, 2) + " " + StatUnit.perSecond.localized());', 'Mirror flag; true prefixes the rate with 2x.'),
        'shoot': a('Variant', '            t.add("[lightgray]" + Stat.reload.localized() + ": " + (mirror ? "2x " : "") + "[white]" + Strings.autoFixed(60f / reload * shoot.shots, 2) + " " + StatUnit.perSecond.localized());', 'Shoot pattern token or null; null throws at shoot.shots after the row.'),
        'shoot_shots': a('int', '            t.add("[lightgray]" + Stat.reload.localized() + ": " + (mirror ? "2x " : "") + "[white]" + Strings.autoFixed(60f / reload * shoot.shots, 2) + " " + StatUnit.perSecond.localized());', 'Shoot pattern shot count in the rate formula.'),
        'stat_per_second_localized': a('Variant', '            t.add("[lightgray]" + Stat.reload.localized() + ": " + (mirror ? "2x " : "") + "[white]" + Strings.autoFixed(60f / reload * shoot.shots, 2) + " " + StatUnit.perSecond.localized());', 'StatUnit.perSecond localized callee result.'),
    }
    method_outputs = {
        'ops': a('Array', '        StatValues.ammo(ObjectMap.of(u, bullet)).display(t);', 'Ordered descriptor ops: row/add per block, then the ammo display with unit, bullet and table-null flag.'),
        'inaccuracy_block': a('bool', '        if(inaccuracy > 0){', 'True when inaccuracy is strictly positive.'),
        'inaccuracy_int': a('Variant', '            t.add("[lightgray]" + Stat.inaccuracy.localized() + ": [white]" + (int)inaccuracy + " " + StatUnit.degrees.localized());', 'The truncating int cast of inaccuracy, null when the block is skipped or throws at the row.'),
        'reload_block': a('Variant', '        if(!alwaysContinuous && reload > 0 && !bullet.killShooter){', 'True when the reload block runs, false when the guard skips, null when the guard itself throws.'),
        'auto_fixed': a('Variant', '            t.add("[lightgray]" + Stat.reload.localized() + ": " + (mirror ? "2x " : "") + "[white]" + Strings.autoFixed(60f / reload * shoot.shots, 2) + " " + StatUnit.perSecond.localized());', 'Arc autoFixed(rate, 2) truncation text, null when the block does not produce it.'),
        'ammo_displayed': a('bool', '        StatValues.ammo(ObjectMap.of(u, bullet)).display(t);', 'True when the ammo display op runs; it always runs unless an earlier leg throws.'),
        'thrown_error': a('Variant', '    public void addStats(UnitType u, Table t){', 'NullPointerException for a null table row, null bullet guard read or null shoot, else null.'),
        'thrown_stage': a('Variant', '    public void addStats(UnitType u, Table t){', 'table_row, bullet_kill_shooter or shoot_shots, else null.'),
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
        ('N2917', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2917', {})
    source_symbols.upsert_source_slice(GODOT, 'N2917', dict(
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
