"""Register Administration.getKickTime(String, String) (N2616, bundled).

Administration.getKickTime(String, String) (Administration.java:108-110) is one of the
fifteen bundled methods of N2616 (batch C8-28
SLOT-A1, Tier A: Administration outer x15):
    public long getKickTime(String uuid, String ip){
        return Math.max(getInfo(uuid).lastKicked, kickedIPs.get(ip, 0L));
on `public class Administration` (Administration.java:23).
Frame (C8-26 SLOT-A6): getInfo(uuid).lastKicked is precomputed as last_kicked and kickedIPs.get(ip, 0L) as kicked_ip_time (the ObjectMap.get default 0 is already included); the GD function only applies Math.max via maxi().
GD home: SourceAdministrationState.gd (canonical-only -- the
java_source has no "/type/" segment, nothing
mirrors into the type JSONs).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD f0852cc3 (2026-12-08)
that the java_method is 0-hit in the ledger
(whitespace-normalized), the decl+return pair
is 0-hit in every slice's exact_exprs, the
registry has no sibling symbol for this
method and the GD symbol is 0-hit before this
slice.

Bundled-slice note: this script registers ONLY
Administration.getKickTime(String, String). The other fourteen methods of
the bundle have their own register scripts and
merge into the SAME N2616 ledger entry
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
JAVA_FILE = 'core/src/mindustry/net/Administration.java'
PROOF = '/root/C08AdministrationGetKickTimeProof'
OWNER = 'SourceAdministrationState.source_administration_get_kick_time_state'
TESTS = [
    'test_c08_administration_get_kick_time_registration',
    'test_all_c08_administration_get_kick_time_input_evidence_is_exact',
    'test_administration_get_kick_time_state',
    'test_reference_graph_and_actual_c08_administration_get_kick_time'
]
# The slice sources the N2616 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/net/Administration.java',
]
DECL = '    public long getKickTime(String uuid, String ip){'
FORMULA = '        return Math.max(getInfo(uuid).lastKicked, kickedIPs.get(ip, 0L));'
EXACT_EXPRS = [
    '    public long getKickTime(String uuid, String ip){',
    '        return Math.max(getInfo(uuid).lastKicked, kickedIPs.get(ip, 0L));',
    'public class Administration{',
]
JAVA_METHOD = 'Administration.getKickTime(String, String)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Administration.getKickTime(String, String) Windows Godot proof -- debt in GOAL.md section 5: the N2616 proof runs headless on Linux here and waits for a Windows Godot run.',
    'Administration.getKickTime(String, String) is CLEAN, verified by the main thread (2026-12-08, HEAD f0852cc3): java_method 0-hit (whitespace-normalized), the decl+return pair 0-hit in ledger exact_exprs, the registry has no sibling symbol and the GD symbol is 0-hit. No twin-register needed. The closing `    }` and the class line in EXACT_EXPRS are generic literals shared by many slices -- not twins (the pair decides, the N2493 precedent).',
    'Frame (C8-26 SLOT-A6): getInfo(uuid).lastKicked is precomputed as last_kicked and kickedIPs.get(ip, 0L) as kicked_ip_time (the ObjectMap.get default 0 is already included); the GD function only applies Math.max via maxi().',
    'Bundled-slice note: this script registers ONLY Administration.getKickTime(String, String). The other fourteen methods of the N2616 bundle have their own register scripts and merge into the SAME N2616 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'GD maxi() is the int Math.max -- both inputs are ints, so no float promotion.',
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
        'last_kicked': a('int', FORMULA, 'The getInfo(uuid).lastKicked value the frame precomputed (Administration.java:109): when the player was last kicked.'),
        'kicked_ip_time': a('int', FORMULA, 'The kickedIPs.get(ip, 0L) value the frame precomputed (Administration.java:109): the ObjectMap.get default 0 is already included.'),
    }
    method_outputs = {
        'kick_time': a('int', FORMULA, 'Math.max(getInfo(uuid).lastKicked, kickedIPs.get(ip, 0L)) (Administration.java:109): the time at which the player would be pardoned for a kick (0 means never kicked).'),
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
        ('N2616', OWNER, 'source_administration_get_kick_time_state', JAVA_FILE, 'mindustry.net.Administration', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Administration.getKickTime(String, String) state from Administration.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Administration.getKickTime(String, String) state from Administration.java.'))
        all_names.extend(names)

    # The N2616 ledger entry is shared by the fifteen bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2616', {})
    source_symbols.upsert_source_slice(GODOT, 'N2616', dict(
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
