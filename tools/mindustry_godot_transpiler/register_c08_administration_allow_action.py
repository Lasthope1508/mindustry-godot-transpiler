"""Administration.allowAction(Player, ActionType, Tile, Cons<PlayerAction>) register (N2751, bundled).

Administration.allowAction(Player, ActionType, Tile, Cons<PlayerAction>) (core/src/mindustry/net/Administration.java) is one of the five bundled
methods of N2751 (batch C8-55, C8-36 SLOT-B16, Tier B, CANONICAL-ONLY).
Frame (draft C8-36 SLOT-B16): player/action descriptor + filter-result list; allowAction/4 delegates the sibling source_administration_allow_action_setter_state of the same slice with setter_action {tile} merged under the outer setter fields (Java order: action.set(player, type, tile) runs before setter.get(action), so the outer setter may overwrite tile); null player is always allowed with no setter call and no filter evaluation.

Boundary (confirmed 2026-12-13): the 5 Administration Tier-C methods transferred to the Windows line per docs/superpowers/handoffs/2026-12-08-c08-net-tier-c-transfer.md are forceSave/banPlayerIP/banPlayerID/unbanPlayerIP/unbanPlayerID (N3023-N3027 on PR #52, names published by the Windows line 2026-12-13); the 5 methods of N2751 are outside that set and stay on the VM line. forceSave/banPlayerIP/banPlayerID/unbanPlayerIP/unbanPlayerID are NOT ported here.

NOT a twin-register: java_method is 0-hit in the ledger (exact, shorthand and
raw-type forms) and every distinctive decl/body line is 0-hit in ledger
exact_exprs; the class line is decl-share only, so the decl+body pair is
clean. No twin-register needed.
One slice source for the method itself: core/src/mindustry/net/Administration.java.

Bundled-slice note: this script registers ONLY Administration.allowAction(Player, ActionType, Tile, Cons<PlayerAction>). The other
four methods of N2751 (Administration.allowAction(Player, ActionType, Tile, Cons<PlayerAction>); Administration.allowAction(Player, ActionType, Cons<PlayerAction>); Administration.filterMessage(Player, String); Administration.setPlayerLimit(int); Administration.Config.set(Object)) have their own register scripts
and merge into the SAME N2751 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order preserving, so the
scripts run in draft order. CANONICAL-ONLY: no java_source is under
/type/, so NO mirror contract is created in the type
JSONs for this bundle.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/Administration.java'
PROOF = '/root/C08AdministrationAllowActionProof'
OWNER = 'SourceAdministrationState.source_administration_allow_action_state'
TESTS = ['test_c08_administration_allow_action_registration', 'test_all_c08_administration_allow_action_input_evidence_is_exact', 'test_allow_action_state', 'test_reference_graph_and_actual_c08_administration_allow_action']
SLICE_SOURCES = ['core/src/mindustry/net/Administration.java']
EXACT_EXPRS = ['public class Administration{', '    public boolean allowAction(Player player, ActionType type, Tile tile, Cons<PlayerAction> setter){', '        return allowAction(player, type, action -> setter.get(action.set(player, type, tile)));']
JAVA_METHOD = 'Administration.allowAction(Player, ActionType, Tile, Cons<PlayerAction>)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Administration.allowAction(Player, ActionType, Tile, Cons<PlayerAction>) Windows Godot proof -- debt in GOAL.md section 5: the N2751 proof runs headless on Linux here and waits for a Windows Godot run.', 'Administration.allowAction(Player, ActionType, Tile, Cons<PlayerAction>) is CLEAN, verified at HEAD 2d75f980: java_method is 0-hit in the ledger (exact, shorthand and raw-type forms) and every distinctive decl/body line is 0-hit in ledger exact_exprs; the class line is decl-share only, so the decl+body pair is clean. No twin-register needed.', 'Boundary (confirmed 2026-12-13): the 5 Administration Tier-C methods transferred to the Windows line per docs/superpowers/handoffs/2026-12-08-c08-net-tier-c-transfer.md are forceSave/banPlayerIP/banPlayerID/unbanPlayerIP/unbanPlayerID (N3023-N3027 on PR #52, names published by the Windows line 2026-12-13); the 5 methods of N2751 are outside that set and stay on the VM line. forceSave/banPlayerIP/banPlayerID/unbanPlayerIP/unbanPlayerID are NOT ported here.', 'Frame (C8-36 SLOT-B16): player/action descriptor + filter-result list; allowAction/4 delegates the sibling source_administration_allow_action_setter_state of the same slice with setter_action {tile} merged under the outer setter fields (Java order: action.set(player, type, tile) runs before setter.get(action), so the outer setter may overwrite tile); null player is always allowed with no setter call and no filter evaluation.', 'The other four methods of the N2751 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Administration.allowAction(Player, ActionType, Tile, Cons<PlayerAction>).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2751.']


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
        'player': a('Variant', '    public boolean allowAction(Player player, ActionType type, Tile tile, Cons<PlayerAction> setter){', 'Player descriptor, or null for server actions (always allowed).'),
        'action_type': a('Variant', '    public boolean allowAction(Player player, ActionType type, Tile tile, Cons<PlayerAction> setter){', 'ActionType descriptor set on the pooled PlayerAction.'),
        'tile': a('Variant', '        return allowAction(player, type, action -> setter.get(action.set(player, type, tile)));', 'Tile descriptor set on the action before the outer setter runs.'),
        'setter_action': a('Dictionary', '        return allowAction(player, type, action -> setter.get(action.set(player, type, tile)));', 'Fields the outer setter Cons writes on the action, applied after tile.'),
        'filter_results': a('Array', '        return allowAction(player, type, action -> setter.get(action.set(player, type, tile)));', 'Precomputed ActionFilter.allow results in actionFilters order; GD applies the short-circuit.'),
    }
    method_outputs = {
        'allowed': a('bool', '        return allowAction(player, type, action -> setter.get(action.set(player, type, tile)));', 'Delegate result: true when every evaluated filter allows, or player is null.'),
        'setter_called': a('bool', '        return allowAction(player, type, action -> setter.get(action.set(player, type, tile)));', 'Whether the setter Cons ran (false only for a null player).'),
        'filters_evaluated': a('int', '        return allowAction(player, type, action -> setter.get(action.set(player, type, tile)));', 'Number of filters evaluated before the verdict (short-circuit count).'),
        'action': a('Variant', '        return allowAction(player, type, action -> setter.get(action.set(player, type, tile)));', 'The pooled PlayerAction descriptor {player, type, tile, ...setter fields}, or null for a null player.'),
        'action_freed': a('bool', '        return allowAction(player, type, action -> setter.get(action.set(player, type, tile)));', 'Whether Pools.free(act) ran (both verdict paths; false for a null player).'),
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
        ('N2751', OWNER, 'source_administration_allow_action', JAVA_FILE, 'mindustry.net.Administration', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Administration.allowAction(Player, ActionType, Tile, Cons<PlayerAction>) state from Administration.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Administration.allowAction(Player, ActionType, Tile, Cons<PlayerAction>) state from Administration.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2751', {})
    source_symbols.upsert_source_slice(GODOT, 'N2751', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.net.Administration'),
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
