"""Register TypeIO.writeController(Writes, UnitController) (N2714, bundled).

TypeIO.writeController(Writes, UnitController) is one of the two bundled
TypeIO write heavy methods of N2714
(batch C8-47 slice 4/5, C8-34 SLOT-C1, Tier C,
canonical-only -- TypeIO lives in io/, nothing
mirrors into the type JSONs).

FRAME APPROVAL: the TypeIO write-frame
(op-list descriptor [[kind, value], ...], kind
b/s/i/f/bool/str/bytes, draft C8-34 section 6.1) was
approved by the main thread on 2026-12-12
~03:09 +07 for slots A1/A2/B1/C1. GD returns
the ordered write ops the Java body would
perform, with Java narrowing replicated in GD;
there is no stream in GD. kind tags the
instanceof chain (player/logic/command/
assembler/other); a null control and a LogicAI
with a null controller both take the else tag
2. CommandAI writes both presence bools, the
target pos floats, the attack tag and pos/id,
the command id byte (-1 when null), the
command queue size byte plus kind-tagged queue
entries, then the stance count byte and one
writeStance byte per stance; stance_ids is the
precomputed hasStance-filtered list.

NOT a twin-register: java_method
`TypeIO.writeController(Writes, UnitController)` is 0-hit in the ledger
(whitespace-normalized, shorthand and raw-type
forms checked), the decl+body pair is 0-hit in
ledger exact_exprs, the registry has 0
`source_type_io_write_controller_state` symbols and the GD symbol is 0-hit
before this slice (FREE-check at HEAD c11b2498).

Bundled-slice note: this script registers ONLY
TypeIO.writeController(Writes, UnitController). The other method
of N2714 has its own register script and
merges into the SAME N2714 ledger entry (combined
java_method / godot_owner / runtime_proof joined
with "; ", the N1800/N2622 precedent); the merge
is idempotent and order preserving, so the
scripts run in draft order.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/TypeIO.java'
PROOF = '/root/C08TypeIOWriteControllerProof'
OWNER = 'SourceTypeIOState.source_type_io_write_controller_state'
TESTS = ['test_c08_type_io_write_controller_registration', 'test_all_c08_type_io_write_controller_input_evidence_is_exact', 'test_type_io_write_controller_state', 'test_reference_graph_and_actual_c08_type_io_write_controller']
SLICE_SOURCES = ['core/src/mindustry/io/TypeIO.java']
EXACT_EXPRS = ['    public static void writeController(Writes write, UnitController control){', '        if(control instanceof Player p){', '            write.b(0);', '            write.i(p.id);', '        }else if(control instanceof LogicAI logic && logic.controller != null){', '            write.b(3);', '            write.i(logic.controller.pos());', '        }else if(control instanceof CommandAI ai){', '            write.b(9);', '            write.bool(ai.attackTarget != null);', '            write.bool(ai.targetPos != null);', '            if(ai.targetPos != null){', '                write.f(ai.targetPos.x);', '                write.f(ai.targetPos.y);', '            if(ai.attackTarget != null){', '                write.b(ai.attackTarget instanceof Building ? 1 : 0);', '                if(ai.attackTarget instanceof Building b){', '                    write.i(b.pos());', '                    write.i(((Unit)ai.attackTarget).id);', '            write.b(ai.command == null ? -1 : ai.command.id);', '            write.b(ai.commandQueue.size);', '            for(var pos : ai.commandQueue){', '                if(pos instanceof Building b){', '                }else if(pos instanceof Unit u){', '                }else if(pos instanceof Vec2 v){', '                    write.b(3);', '            int count = content.unitStances().count(ai::hasStance);', '            write.b(count);', '            for(var stance : content.unitStances()){', '                if(ai.hasStance(stance)){', '                    writeStance(write, stance);', '        }else if(control instanceof AssemblerAI){  //hate', '            write.b(5);', '            write.b(2);', 'public class TypeIO{']
JAVA_METHOD = 'TypeIO.writeController(Writes, UnitController)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['TypeIO.writeController(Writes, UnitController) Windows Godot proof -- debt in GOAL.md section 5: the N2714 proof runs headless on Linux here and waits for a Windows Godot run.', 'TypeIO.writeController(Writes, UnitController) is CLEAN, verified at HEAD c11b2498: java_method 0-hit in the ledger (whitespace-normalized, shorthand/raw forms checked), decl+body pair 0-hit in ledger exact_exprs, registry 0 `source_type_io_write_controller_state` symbols, GD symbol 0-hit. No twin-register needed. The class line in EXACT_EXPRS is a generic literal shared by many slices -- not a twin (the pair decides).', 'Write-frame approval (C8-34 section 6.1): main thread approved the op-list descriptor frame on 2026-12-12 ~03:09 +07 for TypeIO write slots A1/A2/B1/C1. GD returns ordered [[kind, narrowed_value], ...] ops (kind b/s/i/f/bool/str/bytes); Java narrowing replicated in GD via wrapi/float32 narrowing; no stream in GD. kind tags the instanceof chain; null control and LogicAI with null controller take else tag 2. CommandAI order: tag 9, attack bool, targetPos bool, target floats, attack tag+pos/id, command id byte (-1 null), queue size byte, kind-tagged queue entries (building 0/unit 1/vec2 2/other 3 no payload), stance count byte, writeStance byte per stance; stance_ids precomputed hasStance-filtered in content order.', 'Bundled-slice note: this script registers ONLY TypeIO.writeController(Writes, UnitController); the other N2714 method merges into the same ledger entry via its own register script.', 'Canonical-only bundle: java_source io/TypeIO.java has no /type/, so no type mirror contract is created for N2714.']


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
        'kind': a('String', '        if(control instanceof Player p){', 'Frame input for TypeIO.writeController(Writes, UnitController): instanceof kind tag player/logic/command/assembler/other/null'),
        'player_id': a('int', '            write.i(p.id);', 'Frame input for TypeIO.writeController(Writes, UnitController): precomputed p.id'),
        'logic_controller_is_null': a('bool', '        }else if(control instanceof LogicAI logic && logic.controller != null){', 'Frame input for TypeIO.writeController(Writes, UnitController): true models logic.controller == null'),
        'logic_controller_pos': a('int', '            write.i(logic.controller.pos());', 'Frame input for TypeIO.writeController(Writes, UnitController): precomputed logic.controller.pos()'),
        'attack_target_is_null': a('bool', '            write.bool(ai.attackTarget != null);', 'Frame input for TypeIO.writeController(Writes, UnitController): true models ai.attackTarget == null'),
        'target_pos_is_null': a('bool', '            write.bool(ai.targetPos != null);', 'Frame input for TypeIO.writeController(Writes, UnitController): true models ai.targetPos == null'),
        'target_x': a('float', '                write.f(ai.targetPos.x);', 'Frame input for TypeIO.writeController(Writes, UnitController): precomputed ai.targetPos.x'),
        'target_y': a('float', '                write.f(ai.targetPos.y);', 'Frame input for TypeIO.writeController(Writes, UnitController): precomputed ai.targetPos.y'),
        'attack_is_building': a('bool', '                write.b(ai.attackTarget instanceof Building ? 1 : 0);', 'Frame input for TypeIO.writeController(Writes, UnitController): true models ai.attackTarget instanceof Building'),
        'attack_pos': a('int', '                    write.i(b.pos());', 'Frame input for TypeIO.writeController(Writes, UnitController): precomputed building attack target b.pos()'),
        'attack_unit_id': a('int', '                    write.i(((Unit)ai.attackTarget).id);', 'Frame input for TypeIO.writeController(Writes, UnitController): precomputed unit attack target id'),
        'command_is_null': a('bool', '            write.b(ai.command == null ? -1 : ai.command.id);', 'Frame input for TypeIO.writeController(Writes, UnitController): true models ai.command == null'),
        'command_id': a('int', '            write.b(ai.command == null ? -1 : ai.command.id);', 'Frame input for TypeIO.writeController(Writes, UnitController): precomputed ai.command.id'),
        'command_queue': a('Array', '            for(var pos : ai.commandQueue){', 'Frame input for TypeIO.writeController(Writes, UnitController): kind-tagged queue entry dicts {kind building/unit/vec2/other, pos, id, x, y}'),
        'stance_ids': a('Array', '            int count = content.unitStances().count(ai::hasStance);', 'Frame input for TypeIO.writeController(Writes, UnitController): precomputed hasStance-filtered stance ids in content order'),
    }
    method_outputs = {
        'ops': a('Array', '            write.b(9);', 'Result of TypeIO.writeController(Writes, UnitController): ordered op-list descriptor [[kind, narrowed_value], ...] of the write ops Java performs.'),
    }
    return method_inputs, method_outputs


def verify():
    """Check every EXACT_EXPRS line and every input/output
    java_expr appears verbatim in its upstream source, without
    touching any SSOT JSON. Exit 0 when all are present."""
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
        ('N2714', OWNER, 'source_type_io_write_controller_state', JAVA_FILE, 'mindustry.io.TypeIO', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed TypeIO.writeController(Writes, UnitController) state from TypeIO.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed TypeIO.writeController(Writes, UnitController) state from TypeIO.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2714', {})
    source_symbols.upsert_source_slice(GODOT, 'N2714', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.io.TypeIO'),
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
