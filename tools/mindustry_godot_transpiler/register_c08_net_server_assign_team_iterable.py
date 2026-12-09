"""Register NetServer.assignTeam(Player, Iterable) (N2612, bundled).

NetServer.assignTeam(Player, Iterable) (NetServer.java:523-524) is one of the
thirteen bundled methods of N2612 (batch C8-27
SLOT-A2, Tier A: Renderer x6, NetClient x3,
NetServer x4):
    public Team assignTeam(Player current, Iterable<Player> players){
        return assigner.assign(current, players);
on `public class NetServer` (NetServer.java:38).
Frame: assigner is a TeamAssigner strategy object -- the frame supplies the team the strategy assigned for the explicit iterable; the GD function does NOT call the strategy. The `_iterable` suffix follows the second parameter, per the draft convention (arity low = base, the extra param adds its suffix).
GD home: SourceNetState.gd (EXISTING -- appended after the N2602 packet family, Java class order) (canonical-only -- NetServer
lives in core/, nothing mirrors into the type
JSONs).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD 84885222 (2026-12-08)
that the java_method is 0-hit in the ledger
(whitespace-normalized), the decl+return pair
is 0-hit in every slice's exact_exprs, the
registry has no sibling symbol for this
method and the GD symbol is 0-hit before this
slice.

Bundled-slice note: this script registers ONLY
NetServer.assignTeam(Player, Iterable). The other twelve methods of
the bundle have their own register scripts and
merge into the SAME N2612 ledger entry
(combined java_method / godot_owner /
runtime_proof joined with "; ", the
N1800/N2585 precedent); the merge is idempotent
and order preserving, so the scripts run in
bundle order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/NetServer.java'
PROOF = '/root/C08NetServerAssignTeamIterableProof'
OWNER = 'SourceNetState.source_net_server_assign_team_iterable_state'
TESTS = ['test_c08_net_server_assign_team_iterable_registration', 'test_all_c08_net_server_assign_team_iterable_input_evidence_is_exact', 'test_net_server_assign_team_iterable_state', 'test_reference_graph_and_actual_c08_net_server_assign_team_iterable']
# The slice sources the N2612 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/core/NetServer.java',
]
DECL = '    public Team assignTeam(Player current, Iterable<Player> players){'
FORMULA = '        return assigner.assign(current, players);'
EXACT_EXPRS = [
    DECL,
    FORMULA,
    'public class NetServer implements ApplicationListener{',
]
JAVA_METHOD = 'NetServer.assignTeam(Player, Iterable)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'NetServer.assignTeam(Player, Iterable) Windows Godot proof -- debt in GOAL.md section 5: the N2612 proof runs headless on Linux here and waits for a Windows Godot run.',
    'NetServer.assignTeam(Player, Iterable) is CLEAN, verified by the main thread (2026-12-08, HEAD 84885222): java_method 0-hit (whitespace-normalized), the non-generic body literal 0-hit in ledger exact_exprs, the registry has no sibling symbol and the GD symbol is 0-hit. No twin-register needed. The closing `    }` and the class line in EXACT_EXPRS are generic literals shared by many slices -- not twins (the pair decides, the N2493 precedent).',
    'Frame (C8-27 SLOT-A2): assigner is a TeamAssigner strategy object -- the frame supplies the team the strategy assigned for the explicit iterable; the GD function does NOT call the strategy. The `_iterable` suffix follows the second parameter, per the draft convention (arity low = base, the extra param adds its suffix).',
    'Bundled-slice note: this script registers ONLY NetServer.assignTeam(Player, Iterable). The other twelve methods of the N2612 bundle have their own register scripts and merge into the SAME N2612 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'Overload pair with assignTeam(Player) above: same delegate shape, different player source (explicit Iterable vs Groups.player). The two GD functions are separate symbols; neither calls the TeamAssigner strategy.',
]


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
        'assigned_team': a('int', FORMULA, 'The team the TeamAssigner strategy returned for the given player iterable, as the frame resolved it (NetServer.java:523-524): carried by team id.'),
    }
    method_outputs = {
        'team': a('int', FORMULA, 'The assigned team (NetServer.java:524): the assigner result itself, carried by its id -- no team object is constructed.'),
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
        ('N2612', OWNER, 'source_net_server_assign_team_iterable_state', JAVA_FILE, 'mindustry.core.NetServer', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed NetServer.assignTeam(Player, Iterable) state from NetServer.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed NetServer.assignTeam(Player, Iterable) state from NetServer.java.'))
        all_names.extend(names)

    # The N2612 ledger entry is shared by the thirteen bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2612', {})
    source_symbols.upsert_source_slice(GODOT, 'N2612', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.core.NetServer'),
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
