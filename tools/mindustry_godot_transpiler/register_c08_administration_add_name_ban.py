"""Administration.addNameBan(String) register (N2695, bundled).

Administration.addNameBan(String) (core/src/mindustry/net/Administration.java) is one of the six bundled
methods of N2695 (batch C8-43, C8-33 SLOT-B8, Tier B, CANONICAL-ONLY).
Frame (draft C8-33 SLOT-B8): state Dictionary mutated in place; banned_names entries are {pattern: String, flags: int} with flags = Pattern.CASE_INSENSITIVE = 2; compile failure is precomputed as compile_error (Java throws before add/save, so state and modified stay untouched).

Boundary (recorded 2026-12-11): Administration Tier-C (5 methods) transferred to the Windows line per docs/superpowers/handoffs/2026-12-08-c08-net-tier-c-transfer.md; cross-check of draft C8-33 section 6.3 + draft C8-30 section A.3 shows the transferred 5 are the ban/unban IP/ID family + forceSave (or the ban family incl. banPlayer) -- these 6 save-flag mutators are outside that set and stay on the VM line. banPlayer/banIP/unbanIP/banID/unbanID/forceSave are NOT ported here.

NOT a twin-register: java_method is 0-hit in the ledger and every distinctive decl/body line is 0-hit in ledger exact_exprs; the shared call line `PlayerInfo info = getCreateInfo(id);` also appears in N2616 (a different method) and the class line is decl-share, so the decl+body pair is clean. No twin-register needed.
One slice source for the method itself: core/src/mindustry/net/Administration.java.

Bundled-slice note: this script registers ONLY Administration.addNameBan(String). The other
five methods of N2695 (Administration.removeSubnetBan(String); Administration.addSubnetBan(String); Administration.addNameBan(String); Administration.adminPlayer(String, String); Administration.unAdminPlayer(String); Administration.save()) have their own register scripts
and merge into the SAME N2695 ledger entry (combined java_method /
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
PROOF = '/root/C08AdministrationAddNameBanProof'
OWNER = 'SourceAdministrationState.source_administration_add_name_ban_state'
TESTS = ['test_c08_administration_add_name_ban_registration', 'test_all_c08_administration_add_name_ban_input_evidence_is_exact', 'test_administration_add_name_ban_state', 'test_reference_graph_and_actual_c08_administration_add_name_ban']
SLICE_SOURCES = ['core/src/mindustry/net/Administration.java']
EXACT_EXPRS = ['public class Administration{', '    public Seq<Pattern> bannedNames = new Seq<>();', '    public void addNameBan(String regex) throws PatternSyntaxException{', '        bannedNames.add(Pattern.compile(regex, Pattern.CASE_INSENSITIVE));', '        save();']
JAVA_METHOD = 'Administration.addNameBan(String)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Administration.addNameBan(String) Windows Godot proof -- debt in GOAL.md section 5: the N2695 proof runs headless on Linux here and waits for a Windows Godot run.', 'Administration.addNameBan(String) is CLEAN, verified at HEAD a203eeab: java_method `Administration.addNameBan(String)` is 0-hit in the ledger and every distinctive decl/body line is 0-hit in ledger exact_exprs; the shared getCreateInfo call line also appears in N2616 (different method) and the class line is decl-share, so the decl+body pair is clean. No twin-register needed.', 'Boundary (recorded 2026-12-11): Administration Tier-C (5 methods) transferred to the Windows line per docs/superpowers/handoffs/2026-12-08-c08-net-tier-c-transfer.md; cross-check of draft C8-33 section 6.3 + draft C8-30 section A.3 shows the transferred 5 are the ban/unban IP/ID family + forceSave (or the ban family incl. banPlayer) -- these 6 save-flag mutators are outside that set and stay on the VM line. banPlayer/banIP/unbanIP/banID/unbanID/forceSave are NOT ported here.', 'Frame (C8-33 SLOT-B8): state Dictionary mutated in place; banned_names entries are {pattern: String, flags: int} with flags = Pattern.CASE_INSENSITIVE = 2; compile failure is precomputed as compile_error (Java throws before add/save, so state and modified stay untouched).', 'The other five methods of the N2695 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Administration.addNameBan(String).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2695.']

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
        'regex': a('String', '    public void addNameBan(String regex) throws PatternSyntaxException{', 'Regex source compiled with Pattern.CASE_INSENSITIVE (flag 2).'),
        'compile_error': a('String', '        bannedNames.add(Pattern.compile(regex, Pattern.CASE_INSENSITIVE));', 'Precomputed Pattern.compile failure text; empty when the regex compiles. Non-empty models the thrown PatternSyntaxException: nothing is added and save() is not reached.'),
        'state': a('Dictionary', '        bannedNames.add(Pattern.compile(regex, Pattern.CASE_INSENSITIVE));', 'Administration state snapshot {subnet_bans, banned_names, player_info, modified}; mutated in place.'),
    }
    method_outputs = {
        'state': a('Dictionary', '        bannedNames.add(Pattern.compile(regex, Pattern.CASE_INSENSITIVE));', 'Same state Dictionary with {pattern, flags} appended on success.'),
        'modified': a('bool', '        save();', 'Modified flag after the call; set only on successful compile + save().'),
        'error': a('String', '    public void addNameBan(String regex) throws PatternSyntaxException{', 'Empty on success, or the PatternSyntaxException text when compile fails.'),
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
        ('N2695', OWNER, 'source_administration_add_name_ban', JAVA_FILE, 'mindustry.net.Administration', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Administration.addNameBan(String) state from Administration.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Administration.addNameBan(String) state from Administration.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2695', {})
    source_symbols.upsert_source_slice(GODOT, 'N2695', dict(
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
