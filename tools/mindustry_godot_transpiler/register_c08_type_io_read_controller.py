"""TypeIO.readController(Reads, UnitController) (N2849, single).

TypeIO.readController(Reads, UnitController) is the single method of N2849 (research C8-40 SLOT-C12, Tier C, canonical-only -- TypeIO lives in io/, nothing mirrors into the type JSONs).
Frame: stream/entity-descriptor confirmed by main thread at numbering N2849 per TypeIO stream precedents N2818/N2819/N2820; inputs are the already-read stream values plus callee-result tokens (player/building/unit/command), ops pins the exact Java read order; no F1-F6, no twin-register. Dependency-evidence lines owned by other slices are not re-claimed.
FREE-check 6 steps at HEAD 1a6d56f9 (2026-12-18): java_method exact + prefix TypeIO.readController( + shorthand/bare 0-hit, distinctive body lines 0-hit in ledger exact_exprs, registry stem 0-hit, planned files absent, GD symbol 0-hit, N2849 free, ledger 2312 / registry 22233 before slice. No twin.
GD home per draft stem: SourceTypeIOState.gd, after writeController and before writeKick (Java order).
"""

import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/TypeIO.java'
PROOF = '/root/C08TypeIOReadControllerProof'
OWNER = 'SourceTypeIOState.source_type_io_read_controller_state'
PREFIX = 'source_type_io_read_controller_state'
TESTS = ['test_c08_type_io_read_controller_registration', 'test_all_c08_type_io_read_controller_input_evidence_is_exact', 'test_type_io_read_controller_state', 'test_reference_graph_and_actual_c08_type_io_read_controller']
SLICE_SOURCES = ['core/src/mindustry/io/TypeIO.java']
EXACT_EXPRS = ['    public static UnitController readController(Reads read, UnitController prev){', '        byte type = read.b();', '            Player player = Groups.player.getByID(id);', '            if(player == null) return prev;', '            if(prev instanceof LogicAI pai){', '                out.controlTimer = LogicAI.logicControlTimeout;', '            CommandAI ai = prev instanceof CommandAI pai ? pai : new CommandAI();', '            boolean hasAttack = read.bool(), hasPos = read.bool();', '                ai.targetPos.set(read.f(), read.f());', '            ai.setupLastPos();', '            ai.readAttackTarget = -1;', '                    ai.attackTarget = world.build(read.i());', '                    ai.attackTarget = Groups.unit.getByID(ai.readAttackTarget = read.i());', '                ai.command = id < 0 ? null : content.unitCommand(id);', '                if(ai.command == null) ai.command = UnitCommand.moveCommand;', '                ai.commandQueue.clear();', '                int length = read.ub();', '                    int commandType = read.b();', '                            if(build != null) ai.commandQueue.add(build);', '                            if(unit != null) ai.commandQueue.add(unit);', '                            ai.commandQueue.add(new Vec2(read.f(), read.f()));', '                ai.setStance(readStance(read));', '                int stances = read.ub();', '            return prev instanceof AssemblerAI ? prev : new AssemblerAI();', '            return (!(prev instanceof AIController) || (prev instanceof LogicAI)) ? new GroundAI() : prev;', 'public class TypeIO{']
JAVA_METHOD = 'TypeIO.readController(Reads, UnitController)'
JAVA_CLASS = 'mindustry.io.TypeIO'
DEFERRED = ['TypeIO.readController(Reads, UnitController) Windows Godot proof -- debt in GOAL.md section 5: the N2849 proof runs headless on Linux here and waits for a Windows Godot run.', 'TypeIO.readController(Reads, UnitController) FREE-check 6 steps at HEAD 1a6d56f9 (2026-12-18): java_method exact + prefix + shorthand/bare 0-hit, distinctive body lines 0-hit in ledger exact_exprs, registry stem 0-hit, planned files absent, GD symbol 0-hit, N2849 free, ledger 2312 / registry 22233 before slice. No twin.', 'Frame: stream/entity-descriptor confirmed by main thread at numbering N2849 per TypeIO stream precedents N2818/N2819/N2820; already-read stream values plus callee-result tokens, ops pins exact Java read order; no F1-F6, no twin-register. Dependency-evidence lines owned by other slices are not re-claimed.', 'Canonical-only bundle: java_source io/TypeIO.java has no /type/, so no type mirror contract is created for N2849.', 'TypeIO.readController(Reads, UnitController) live side effects are descriptor values only: prev_kind tags prev (player/logic/command/assembler/ai/other/null); type 0 player-or-prev, 1 discard int return prev, 3 LogicAI reuse or new with controlTimer 600, command types 4/6/7/8/9 with hasAttack read before hasPos, setupLastPos always, readAttackTarget only assigned in unit attack branch, negative command id skips content lookup and falls back to moveCommand, queue type 7+ cleared with unsigned-byte length and unknown entry kinds reading no payload, stances type 8 single / type 9 unsigned-byte count, type 5 AssemblerAI reuse-or-new, other types new GroundAI unless prev is a non-LogicAI AIController; missing queue/stance entries model stream EOF throw with partial state kept.']

def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'type_byte': a('int', '        byte type = read.b();', 'Source-backed TypeIO.readController(Reads, UnitController) input type_byte.'),
        'prev_kind': a('String', '    public static UnitController readController(Reads read, UnitController prev){', 'Source-backed TypeIO.readController(Reads, UnitController) input prev_kind.'),
        'id_or_pos': a('int', '            int id = read.i();', 'Source-backed TypeIO.readController(Reads, UnitController) input id_or_pos.'),
        'player': a('Variant', '            Player player = Groups.player.getByID(id);', 'Source-backed TypeIO.readController(Reads, UnitController) input player.'),
        'building': a('Variant', '                pai.controller = world.build(pos);', 'Source-backed TypeIO.readController(Reads, UnitController) input building.'),
        'has_attack': a('bool', '            boolean hasAttack = read.bool(), hasPos = read.bool();', 'Source-backed TypeIO.readController(Reads, UnitController) input has_attack.'),
        'has_pos': a('bool', '            boolean hasAttack = read.bool(), hasPos = read.bool();', 'Source-backed TypeIO.readController(Reads, UnitController) input has_pos.'),
        'prev_target_pos_is_null': a('bool', '                if(ai.targetPos == null) ai.targetPos = new Vec2();', 'Source-backed TypeIO.readController(Reads, UnitController) input prev_target_pos_is_null.'),
        'target_x': a('float', '                ai.targetPos.set(read.f(), read.f());', 'Source-backed TypeIO.readController(Reads, UnitController) input target_x.'),
        'target_y': a('float', '                ai.targetPos.set(read.f(), read.f());', 'Source-backed TypeIO.readController(Reads, UnitController) input target_y.'),
        'attack_entity_type': a('int', '                byte entityType = read.b();', 'Source-backed TypeIO.readController(Reads, UnitController) input attack_entity_type.'),
        'attack_id_or_pos': a('int', '                    ai.attackTarget = world.build(read.i());', 'Source-backed TypeIO.readController(Reads, UnitController) input attack_id_or_pos.'),
        'attack_building': a('Variant', '                    ai.attackTarget = world.build(read.i());', 'Source-backed TypeIO.readController(Reads, UnitController) input attack_building.'),
        'attack_unit': a('Variant', '                    ai.attackTarget = Groups.unit.getByID(ai.readAttackTarget = read.i());', 'Source-backed TypeIO.readController(Reads, UnitController) input attack_unit.'),
        'command_id_byte': a('int', '                byte id = read.b();', 'Source-backed TypeIO.readController(Reads, UnitController) input command_id_byte.'),
        'command_name': a('Variant', '                ai.command = id < 0 ? null : content.unitCommand(id);', 'Source-backed TypeIO.readController(Reads, UnitController) input command_name.'),
        'queue_length': a('int', '                int length = read.ub();', 'Source-backed TypeIO.readController(Reads, UnitController) input queue_length.'),
        'queue_entries': a('Array', '                for(int i = 0; i < length; i++){', 'Source-backed TypeIO.readController(Reads, UnitController) input queue_entries.'),
        'stance_count': a('int', '                int stances = read.ub();', 'Source-backed TypeIO.readController(Reads, UnitController) input stance_count.'),
        'stance_ids': a('Array', '                    ai.setStance(readStance(read));', 'Source-backed TypeIO.readController(Reads, UnitController) input stance_ids.'),
    }
    method_outputs = {
        'ops': a('Array', '        byte type = read.b();', 'Source-backed TypeIO.readController(Reads, UnitController) output ops.'),
        'result_kind': a('String', '    public static UnitController readController(Reads read, UnitController prev){', 'Source-backed TypeIO.readController(Reads, UnitController) output result_kind.'),
        'result_is_prev': a('bool', '            if(player == null) return prev;', 'Source-backed TypeIO.readController(Reads, UnitController) output result_is_prev.'),
        'controller': a('Variant', '                pai.controller = world.build(pos);', 'Source-backed TypeIO.readController(Reads, UnitController) output controller.'),
        'control_timer': a('float', '                out.controlTimer = LogicAI.logicControlTimeout;', 'Source-backed TypeIO.readController(Reads, UnitController) output control_timer.'),
        'control_timer_set': a('bool', '                out.controlTimer = LogicAI.logicControlTimeout;', 'Source-backed TypeIO.readController(Reads, UnitController) output control_timer_set.'),
        'target_pos': a('Variant', '                ai.targetPos.set(read.f(), read.f());', 'Source-backed TypeIO.readController(Reads, UnitController) output target_pos.'),
        'target_pos_created': a('bool', '                if(ai.targetPos == null) ai.targetPos = new Vec2();', 'Source-backed TypeIO.readController(Reads, UnitController) output target_pos_created.'),
        'setup_last_pos': a('bool', '            ai.setupLastPos();', 'Source-backed TypeIO.readController(Reads, UnitController) output setup_last_pos.'),
        'read_attack_target': a('int', '            ai.readAttackTarget = -1;', 'Source-backed TypeIO.readController(Reads, UnitController) output read_attack_target.'),
        'attack_target': a('Variant', '                    ai.attackTarget = Groups.unit.getByID(ai.readAttackTarget = read.i());', 'Source-backed TypeIO.readController(Reads, UnitController) output attack_target.'),
        'command': a('Variant', '                if(ai.command == null) ai.command = UnitCommand.moveCommand;', 'Source-backed TypeIO.readController(Reads, UnitController) output command.'),
        'command_changed': a('bool', '                byte id = read.b();', 'Source-backed TypeIO.readController(Reads, UnitController) output command_changed.'),
        'command_lookup_checked': a('bool', '                ai.command = id < 0 ? null : content.unitCommand(id);', 'Source-backed TypeIO.readController(Reads, UnitController) output command_lookup_checked.'),
        'command_queue': a('Array', '                ai.commandQueue.clear();', 'Source-backed TypeIO.readController(Reads, UnitController) output command_queue.'),
        'queue_cleared': a('bool', '                ai.commandQueue.clear();', 'Source-backed TypeIO.readController(Reads, UnitController) output queue_cleared.'),
        'stances': a('Array', '                ai.setStance(readStance(read));', 'Source-backed TypeIO.readController(Reads, UnitController) output stances.'),
        'stances_changed': a('bool', '                ai.setStance(readStance(read));', 'Source-backed TypeIO.readController(Reads, UnitController) output stances_changed.'),
        'player_lookup_checked': a('bool', '            Player player = Groups.player.getByID(id);', 'Source-backed TypeIO.readController(Reads, UnitController) output player_lookup_checked.'),
        'building_checked': a('bool', '                pai.controller = world.build(pos);', 'Source-backed TypeIO.readController(Reads, UnitController) output building_checked.'),
        'throws': a('bool', '                for(int i = 0; i < length; i++){', 'Source-backed TypeIO.readController(Reads, UnitController) output throws.'),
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
    entries = [('N2849', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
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
    existing = ledger.get('N2849', {})
    source_symbols.upsert_source_slice(GODOT, 'N2849', dict(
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
