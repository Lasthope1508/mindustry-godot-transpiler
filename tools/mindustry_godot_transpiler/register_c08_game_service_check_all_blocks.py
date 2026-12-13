"""GameService.checkAllBlocks(Achievement, Block[]) register (N2739, bundled).

GameService.checkAllBlocks(Achievement, Block[]) (core/src/mindustry/service/GameService.java) is one of the six bundled methods of N2739
(batch C8-52 slice 4/5, research C8-36 SLOT-B4, Tier B, CANONICAL-ONLY).
Frame: blocks-built set descriptor: block names checked against the built-name set in blocks order, missing kept in order, scanned pins the contains short-circuit; the all-built leg (including an empty block list) delegates to the sibling Achievement.complete() port.

NOT a twin-register: java_method `GameService.checkAllBlocks(Achievement, Block[])` is 0-hit in the ledger (exact,
shorthand and raw-type forms) and every distinctive body line is 0-hit as a
full exact_expr line and as a substring, so the decl+body pair is clean. The
registry has 0 `source_game_service_check_all_blocks_state` symbols before this slice.

Bundled-slice note: this script registers ONLY GameService.checkAllBlocks(Achievement, Block[]). The other
methods of N2739 have their own register scripts and merge into the SAME
N2739 ledger entry (combined java_method / godot_owner / runtime_proof
joined with "; ", the N1800/N1999 precedent); the merge is idempotent and
order preserving, so the scripts run in draft order. CANONICAL-ONLY: no
java_source is under /type/, so NO mirror contract is created in the type
JSONs for this bundle.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/service/GameService.java'
JAVA_CLASS = 'mindustry.service.GameService'
PROOF = '/root/C08GameServiceCheckAllBlocksProof'
OWNER = 'SourceGameServiceState.source_game_service_check_all_blocks_state'
PREFIX = 'source_game_service_check_all_blocks_state'
TESTS = ['test_c08_game_service_check_all_blocks_registration', 'test_all_c08_game_service_check_all_blocks_input_evidence_is_exact', 'test_game_service_check_all_blocks_state', 'test_reference_graph_and_actual_c08_game_service_check_all_blocks']
SLICE_SOURCES = ['core/src/mindustry/service/GameService.java']
EXACT_EXPRS = ['public class GameService{', '    private void checkAllBlocks(Achievement ach, Block[] blocks){', '        if(!Structs.contains(blocks, t -> !blocksBuilt.contains(t.name))){', '            ach.complete();']
JAVA_METHOD = 'GameService.checkAllBlocks(Achievement, Block[])'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['GameService.checkAllBlocks(Achievement, Block[]) Windows Godot proof -- debt in GOAL.md section 5: the N2739 proof runs headless on Linux here and waits for a Windows Godot run.', 'GameService.checkAllBlocks(Achievement, Block[]) is CLEAN, verified at HEAD f40ad011: java_method exact/shorthand/raw-type 0-hit in the ledger and every distinctive body line 0-hit as a full exact_expr line and as a substring, so the decl+body pair is clean. Registry stem source_game_service_check_all_blocks_state 0-hit before this slice. No twin-register needed.', 'Frame: blocks-built set descriptor: block names checked against the built-name set in blocks order, missing kept in order, scanned pins the contains short-circuit; the all-built leg (including an empty block list) delegates to the sibling Achievement.complete() port. (research C8-36 SLOT-B4 descriptor-frame).', 'The other methods of the N2739 bundle (SStat.add(int), SStat.add(), GameService.init(), GameService.checkAllBlocks(Achievement, Block[]), GameService.save(), GameService.trigger(Trigger, Achievement)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY GameService.checkAllBlocks(Achievement, Block[]).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2739.', 'GameService.checkAllBlocks(Achievement, Block[]) is private in Java; ported as a value-frame descriptor (the GameService.campaign private precedent, N2628).']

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
        'achievement_name': a('String', '    private void checkAllBlocks(Achievement ach, Block[] blocks){', 'Achievement name completed on the all-built leg.'),
        'completed': a('bool', '            ach.complete();', 'Achievement completed cache before the call.'),
        'service_achieved': a('bool', '            ach.complete();', 'Service isAchieved result for the delegated complete() gate.'),
        'blocks': a('Array', '    private void checkAllBlocks(Achievement ach, Block[] blocks){', 'Block name descriptors in blocks order.'),
        'blocks_built': a('Array', '        if(!Structs.contains(blocks, t -> !blocksBuilt.contains(t.name))){', 'Built block name set descriptor.'),
        'ui_present': a('bool', '            ach.complete();', 'Whether ui != null for the delegated console guard.'),
        'consolefrag_present': a('bool', '            ach.complete();', 'Whether ui.consolefrag != null for the delegated guard.'),
        'console_shown': a('bool', '            ach.complete();', 'Precomputed console shown flag.'),
        'username': a('Variant', '            ach.complete();', 'OS.username token for the delegated guard.'),
    }
    method_outputs = {
        'achievement': a('String', '    private void checkAllBlocks(Achievement ach, Block[] blocks){', 'Achievement name echoed.'),
        'all_built': a('bool', '        if(!Structs.contains(blocks, t -> !blocksBuilt.contains(t.name))){', 'True when no block is missing from the built set.'),
        'missing': a('Array', '        if(!Structs.contains(blocks, t -> !blocksBuilt.contains(t.name))){', 'Unbuilt block names in blocks order.'),
        'scanned': a('int', '        if(!Structs.contains(blocks, t -> !blocksBuilt.contains(t.name))){', 'Contains short-circuit point: first missing index + 1, else the block count.'),
        'complete_called': a('bool', '            ach.complete();', 'True when the complete() leg runs.'),
        'completed': a('bool', '            ach.complete();', 'Completed cache after the call.'),
        'blocked_by_console': a('bool', '            ach.complete();', 'True when the delegated console guard blocks completion.'),
        'throws': a('bool', '            ach.complete();', 'True when the delegated guard throws on a null username.'),
        'calls': a('Array', '            ach.complete();', 'Service-call descriptors from the delegated complete().'),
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
        ('N2739', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2739', {})
    source_symbols.upsert_source_slice(GODOT, 'N2739', dict(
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
