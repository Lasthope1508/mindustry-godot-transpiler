"""Administration.PlayerAction.reset() register (N2888, C8-44 SLOT-B1, canonical-only).

Poolable.reset descriptor: exactly nine fields are cleared (item, itemAmount, config, player, type, tile, block, unit, plans). rotation, payload, unitIDs, unitCommand, buildingPositions, pingText and pingX/pingY are not touched and keep stale pooled values -- pinned bug-faithfully.
FREE-check at HEAD 27529db8: ledger 2351 / registry 23420 before slice, N2888 free, planned files absent, GD symbol source_administration_player_action_reset_state 0-hit, java_method/prefix/bare 0-hit. Canonical-only: java_source is net/, no mirror contract touched. GD home SourceAdministrationState.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/Administration.java'
PROOF = '/root/C08AdministrationPlayerActionResetProof'
OWNER = 'SourceAdministrationState.source_administration_player_action_reset_state'
PREFIX = 'source_administration_player_action_reset_state'
TESTS = ['test_c08_administration_player_action_reset_registration', 'test_all_c08_administration_player_action_reset_input_evidence_is_exact', 'test_administration_player_action_reset_state', 'test_reference_graph_and_actual_c08_administration_player_action_reset']
SLICE_SOURCES = ['core/src/mindustry/net/Administration.java']
EXACT_EXPRS = ['            item = null;', '            itemAmount = 0;', '            config = null;', '            player = null;', '            type = null;', '            tile = null;', '            block = null;', '            unit = null;', '            plans = null;']
JAVA_METHOD = 'Administration.PlayerAction.reset()'
JAVA_CLASS = 'mindustry.net.Administration.PlayerAction'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Administration.PlayerAction.reset() Windows Godot proof -- debt in GOAL.md section 5: the N2888 proof runs headless on Linux here and waits for a Windows Godot run.', 'Poolable reset clears exactly 9 fields in Java order (item, itemAmount=0, config, player, type, tile, block, unit, plans); rotation/payload/unitIDs/unitCommand/buildingPositions/pingText/pingX/pingY survive stale. Generic decl public void reset(){ (N2682/N2727) and @Override are already exact-owned elsewhere and are not re-claimed; the nine assignment lines anchor the slice.', 'FREE-check at HEAD 27529db8: java_method Administration.PlayerAction.reset() 0-hit exact/prefix/bare, body literals checked in exact_exprs (generic already-owned lines not re-claimed), registry stem and GD symbol source_administration_player_action_reset_state 0-hit, planned files absent, N2888 free, ledger 2351 / registry 23420 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'state': a('Dictionary', '            item = null;', 'Pooled PlayerAction field state mutated in place by Poolable.reset().')
    }
    method_outputs = {
        'state': a('Dictionary', '            item = null;', 'The same pooled action state after reset.'),
        'item': a('Variant', '            item = null;', 'item cleared to null.'),
        'item_amount': a('int', '            itemAmount = 0;', 'itemAmount cleared to 0.'),
        'config': a('Variant', '            config = null;', 'config cleared to null.'),
        'player': a('Variant', '            player = null;', 'player cleared to null.'),
        'type': a('Variant', '            type = null;', 'type cleared to null.'),
        'tile': a('Variant', '            tile = null;', 'tile cleared to null.'),
        'block': a('Variant', '            block = null;', 'block cleared to null.'),
        'unit': a('Variant', '            unit = null;', 'unit cleared to null.'),
        'plans': a('Variant', '            plans = null;', 'plans cleared to null.'),
        'rotation': a('int', '            plans = null;', 'rotation is NOT reset (bug-faithful): stale value survives pooling.'),
        'payload': a('Variant', '            plans = null;', 'payload is NOT reset (bug-faithful).'),
        'unit_ids': a('Variant', '            plans = null;', 'unitIDs is NOT reset (bug-faithful).'),
        'unit_command': a('Variant', '            plans = null;', 'unitCommand is NOT reset (bug-faithful).'),
        'building_positions': a('Variant', '            plans = null;', 'buildingPositions is NOT reset (bug-faithful).'),
        'ping_text': a('Variant', '            plans = null;', 'pingText is NOT reset (bug-faithful).'),
        'ping_x': a('float', '            plans = null;', 'pingX is NOT reset (bug-faithful).'),
        'ping_y': a('float', '            plans = null;', 'pingY is NOT reset (bug-faithful).')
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
        ('N2888', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2888', {})
    source_symbols.upsert_source_slice(GODOT, 'N2888', dict(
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
