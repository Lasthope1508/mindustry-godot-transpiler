"""Administration.banPlayerID() register (N3025, bundled).

Administration.banPlayerID() (core/src/mindustry/net/Administration.java) is one of the six bundled
methods of N3025 (batch C8-43, C8-33 SLOT-B8, Tier B, CANONICAL-ONLY).
Frame: state Dictionary mutated in place; banPlayerID writes the six settings payloads only when modified and loaded are both true, then resets modified.

Boundary (recorded 2026-12-11): Administration Tier-C (5 methods) transferred to the Windows line per docs/superpowers/handoffs/2026-12-08-c08-net-tier-c-transfer.md; cross-check of draft C8-33 section 6.3 + draft C8-30 section A.3 shows the transferred 5 are the ban/unban IP/ID family + banPlayerID (or the ban family incl. banPlayer) -- these 6 save-flag mutators are outside that set and stay on the VM line. banPlayer/banIP/unbanIP/banID/unbanID/banPlayerID are NOT ported here.

NOT a twin-register: java_method is 0-hit in the ledger and every distinctive decl/body line is 0-hit in ledger exact_exprs; the shared call line `PlayerInfo info = getCreateInfo(id);` also appears in N2616 (a different method) and the class line is decl-share, so the decl+body pair is clean. No twin-register needed.
One slice source for the method itself: core/src/mindustry/net/Administration.java.

Bundled-slice note: this script registers ONLY Administration.banPlayerID(). The other
five methods of N3025 (Administration.removeSubnetBan(String); Administration.addSubnetBan(String); Administration.addNameBan(String); Administration.adminPlayer(String, String); Administration.unAdminPlayer(String); Administration.banPlayerID()) have their own register scripts
and merge into the SAME N3025 ledger entry (combined java_method /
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
PROOF = '/root/C08AdministrationBanPlayerIdProof'
OWNER = 'SourceAdministrationState.source_administration_ban_player_id_state'
TESTS = ['test_c08_administration_ban_player_id_registration', 'test_all_c08_administration_ban_player_id_input_evidence_is_exact', 'test_administration_ban_player_id_state', 'test_reference_graph_and_actual_c08_administration_ban_player_id']
SLICE_SOURCES = ['core/src/mindustry/net/Administration.java']
EXACT_EXPRS = ['public class Administration{', '    public boolean banPlayerID(String id){', '        if(playerInfo.containsKey(id) && playerInfo.get(id).banned)', '            return false;', '        getCreateInfo(id).banned = true;', '        save();', '        Events.fire(new PlayerBanEvent(Groups.player.find(p -> id.equals(p.uuid())), id));', '        return true;']
JAVA_METHOD = 'Administration.banPlayerID(String)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = [
    'Administration.banPlayerID() source settings backend is represented by the persisted result flag; the Godot adapter does not write host Core.settings.',
    'Administration.banPlayerID() exact source expressions are registered and independently verified against Administration.java.',
    'The remaining four Administration Tier-C methods are separate Windows slices and are not claimed by this register script.',
    'CANONICAL-ONLY: no java_source is under /type/, so no mirror contract is created in the type JSONs.',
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
        'id': a('String', '    public boolean banPlayerID(String id){', 'Player UUID key into the player_info frame.'),
        'state': a('Dictionary', '        getCreateInfo(id).banned = true;', 'Administration state snapshot with player_info and banned fields; mutated in place.'),
    }
    method_outputs = {
        'state': a('Dictionary', '        getCreateInfo(id).banned = true;', 'Same state Dictionary with the selected PlayerInfo marked banned.'),
        'modified': a('bool', '        save();', 'Modified flag after a newly applied ID ban; duplicate bans preserve the prior flag.'),
        'banned': a('bool', '        return true;', 'Whether the ID was newly banned; duplicate ID returns false.'),
        'event_fired': a('bool', '        Events.fire(new PlayerBanEvent(Groups.player.find(p -> id.equals(p.uuid())), id));', 'Derived proof marker for the source PlayerBanEvent side effect.'),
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
        ('N3025', OWNER, 'source_administration_ban_player_id', JAVA_FILE, 'mindustry.net.Administration', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Administration.banPlayerID() state from Administration.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Administration.banPlayerID() state from Administration.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N3025', {})
    source_symbols.upsert_source_slice(GODOT, 'N3025', dict(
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
