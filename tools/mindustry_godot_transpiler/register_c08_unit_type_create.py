"""UnitType.create(Team) (N2783, bundled).

UnitType.create(Team) is one of the six UnitType create/spawn
methods of N2783 (research C8-38 SLOT-B6, Tier B,
MIRROR -- the bundle java_source contains /type/).

Frame: entity-descriptor frame confirmed by the main thread at numbering 2026-12-15 (research C8-38 SLOT-B6, precedent Weather entity N2760 / B5 N2782): create entity descriptor with ops in Java order, spawn overloads delegate sibling-to-sibling in GD with team/position/rotation defaults pinned per overload; the Cons spawn callee is a descriptor op, not slotted. supportsEnv/isBanned/getDependencies/senseObject twin-pending are NOT slotted.

GD home: SourceUnitTypeState.gd; functions inserted in Java order after create_controller_state (550) and before has_weapons_state (631). MIRROR: the bundle java_source contains /type/ (UnitType), so after all six register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners is created manually (upsert_source_api_contract + shard rebuild, slices shard before contracts shard) -- it does not auto-generate from this script.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD 6d8e2a93 (2026-12-15) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator, shorthand
forms checked; registry stem hits for unit_type_create
are create_controller siblings only), the decl+body
pair 0-hit in every slice's exact_exprs, the registry
has 0 `source_unit_type_create_state` symbols, planned files absent, and
the GD symbol 0-hit before this slice.

Bundled-slice note: this script registers ONLY
UnitType.create(Team). The other five methods of the bundle have
their own register scripts and merge into the SAME
N2783 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the
N1800/N2701 precedent); the merge is idempotent
and order preserving, so the scripts run in bundle
order and any single run leaves the entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/UnitType.java'
JAVA_CLASS = 'mindustry.type.UnitType'
PROOF = '/root/C08UnitTypeCreateProof'
OWNER = 'SourceUnitTypeState.source_unit_type_create_state'
PREFIX = 'source_unit_type_create_state'
TESTS = ['test_c08_unit_type_create_registration', 'test_all_c08_unit_type_create_input_evidence_is_exact', 'test_unit_type_create_state', 'test_reference_graph_and_actual_c08_unit_type_create']
SLICE_SOURCES = ['core/src/mindustry/type/UnitType.java']
EXACT_EXPRS = ['    public Unit create(Team team){', '        Unit unit = constructor.get();', '        unit.team = team;', '        unit.setType(this);', '        if(unit.controller() instanceof CommandAI command && defaultCommand != null){', '            command.command = defaultCommand;', '        }', '        for(var ability : unit.abilities){', '            ability.created(unit);', '        }', '        unit.elevation = flying ? 1f : 0;', '        unit.heal();', '        if(unit instanceof TimedKillc u){', '            u.lifetime(lifetime);', '        }', '        return unit;', '    }']
JAVA_METHOD = 'UnitType.create(Team)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['UnitType.create(Team) Windows Godot proof -- debt in GOAL.md section 5: the N2783 proof runs headless on Linux here and waits for a Windows Godot run.', 'UnitType.create(Team) is CLEAN, verified FREE-check 6 steps at HEAD 6d8e2a93 (2026-12-15): java_method 0-hit (whitespace-normalized, `(` terminator, shorthand checked; unit_type_create registry hits are create_controller siblings), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_unit_type_create_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame (research C8-38 SLOT-B6): entity-descriptor frame confirmed by the main thread at numbering 2026-12-15 (research C8-38 SLOT-B6, precedent Weather entity N2760 / B5 N2782): create entity descriptor with ops in Java order, spawn overloads delegate sibling-to-sibling in GD with team/position/rotation defaults pinned per overload; the Cons spawn callee is a descriptor op, not slotted. supportsEnv/isBanned/getDependencies/senseObject twin-pending are NOT slotted.', "Bundled-slice note: this script registers ONLY UnitType.create(Team). The six methods of the N2783 bundle (UnitType.create(Team); UnitType.spawn(Team, float, float, float); UnitType.spawn(Team, float, float); UnitType.spawn(float, float); UnitType.spawn(Team, Position); UnitType.spawn(Position)) have their own register scripts and merge into the SAME N2783 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2701 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", "GD home: SourceUnitTypeState.gd, Java order after create_controller_state (550), before has_weapons_state (631). MIRROR: bundle java_source contains /type/ (UnitType); merged contract keyed by '; '-joined godot_owner of ALL bundle owners created manually (upsert_source_api_contract + shard rebuild, slices before contracts).", 'UnitType.create(Team) live side effects are descriptor ops only; no live unit/team/entity object is ported.']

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
        'type_desc': a('Dictionary', '    public Unit create(Team team){', 'UnitType descriptor {flying, lifetime, default_command (null when unset)}; this.'),
        'team': a('Variant', '    public Unit create(Team team){', 'Team descriptor assigned to unit.team; identity preserved.'),
        'unit': a('Dictionary', '        Unit unit = constructor.get();', 'Constructor-result unit descriptor {abilities, controller_is_command_ai, is_timed_kill}; mutated in place.'),
    }
    method_outputs = {
        'unit': a('Dictionary', '        return unit;', 'The same unit descriptor by identity, team/elevation/command mutated.'),
        'ops': a('Array', '        unit.setType(this);', 'Descriptor ops in Java order: set_team, set_type, optional set_command, ability_created per ability, heal, optional set_lifetime.'),
        'elevation': a('float', '        unit.elevation = flying ? 1f : 0;', '1.0 when flying, else 0.0.'),
        'command_assigned': a('bool', '            command.command = defaultCommand;', 'True only when controller is CommandAI and default_command is not null.'),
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
        ('N2783', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2783', {})
    source_symbols.upsert_source_slice(GODOT, 'N2783', dict(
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
