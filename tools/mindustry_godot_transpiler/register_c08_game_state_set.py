"""GameState.set(State) register (N2885, C8-43 SLOT-B1 part 1, canonical-only).

Event-descriptor frame approved 2026-12-22 (draft C8-43 SLOT-B1): GD receives the current state token and the target state token and returns the resulting state plus descriptor ops in Java order. Twin-register: the declaration line public void set(State astate){ is already an exact_expr of N2123 (quoted there as dependency evidence for GameState.isPaused) and is NOT re-claimed here; only the four unowned body lines are claimed. Semantics: if(state == astate) return -- no StateChangeEvent fires when the state does not change; on change Events.fire(new StateChangeEvent(state, astate)) runs BEFORE state = astate, so handlers still read the old state; ops pin fire(from,to) then assign(to). A null target differs from any enum state and fires, leaving state null; null to null is the no-op leg.
FREE-check at HEAD 5755fd17: java_method GameState.set(State) 0-hit (prefix GameState.set( 0-hit, bare GameState.set 0-hit), body literals unowned in exact_exprs (decl owned N2123 only), registry stem source_game_state_set_state and GD symbol 0-hit, planned files absent, N2885 free, ledger 2348 / registry 23372 before slice. Canonical-only: java_source is core/, no mirror contract touched. GD home SourceGameState.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/GameState.java'
PROOF = '/root/C08GameStateSetProof'
OWNER = 'SourceGameState.source_game_state_set_state'
PREFIX = 'source_game_state_set_state'
TESTS = ['test_c08_game_state_set_registration', 'test_all_c08_game_state_set_input_evidence_is_exact', 'test_game_state_set_state', 'test_reference_graph_and_actual_c08_game_state_set']
SLICE_SOURCES = ['core/src/mindustry/core/GameState.java']
EXACT_EXPRS = ['        //nothing to change.', '        if(state == astate) return;', '        Events.fire(new StateChangeEvent(state, astate));', '        state = astate;']
JAVA_METHOD = 'GameState.set(State)'
JAVA_CLASS = 'mindustry.core.GameState'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['GameState.set(State) Windows Godot proof -- debt in GOAL.md section 5: the N2885 proof runs headless on Linux here and waits for a Windows Godot run.', 'Twin-register approved 2026-12-22 (draft C8-43 SLOT-B1): declaration public void set(State astate){ is an exact_expr of owner N2123 and is not re-claimed; this slice claims only the four body lines. Event-descriptor frame: current state token plus target token in, resulting state and ops out. Equal states return without firing StateChangeEvent; on change the event fires with (from=old state, to=astate) before the assignment, so handlers observe the old state -- ops are [fire, StateChangeEvent, from, to] then [assign, to]. Null target fires from any enum state and leaves state null; null to null is a no-op. Enum identity is token equality (paused/playing/menu).', 'FREE-check at HEAD 5755fd17: java_method GameState.set(State) 0-hit, prefix and bare-name 0-hit, body literals unowned, decl owned N2123, registry stem and GD symbol source_game_state_set_state 0-hit, planned files absent, N2885 free, ledger 2348 / registry 23372 before slice. Canonical-only (core/ source), mirror contracts untouched.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'current_state': a('Variant', '        if(state == astate) return;', 'Current state token (paused/playing/menu) or null.'),
        'astate': a('Variant', '        state = astate;', 'Target state token or null.'),
    }
    method_outputs = {
        'state': a('Variant', '        state = astate;', 'Resulting state: astate on change, unchanged on no-op.'),
        'changed': a('bool', '        //nothing to change.', 'False only when state equals astate and nothing fires.'),
        'ops': a('Array', '        Events.fire(new StateChangeEvent(state, astate));', 'Fire StateChangeEvent(from,to) before assign(to); empty on no-op.'),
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
        ('N2885', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2885', {})
    source_symbols.upsert_source_slice(GODOT, 'N2885', dict(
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
