"""TeamEntries.load() register (N2885, C8-43 SLOT-B1 part 2, canonical-only).

Descriptor no-op frame approved 2026-12-22 (draft C8-43 SLOT-B1): the Java body is only comments -- a TODO plus four commented-out TeamEntry constructions -- so the behavior is an absolute no-op: no entry is created or registered and nothing fires, on every call. Exact claim is the six distinctive comment lines, all unowned; the generic declaration public static void load(){ is already an exact_expr of many earlier load slices (N2802, N2843-N2847, N3001) and is NOT re-claimed. Proof pins empty ops and empty entries.
FREE-check at HEAD 5755fd17: java_method TeamEntries.load() 0-hit (prefix TeamEntries.load( 0-hit, bare TeamEntries 0-hit), comment body literals unowned in exact_exprs, registry stem source_team_entries_load_state and GD symbol 0-hit, planned files absent, N2885 free, ledger 2348 / registry 23372 before slice. Canonical-only: java_source is content/, no mirror contract touched. GD home SourceContentRegistryRuntimeState after the other content load descriptors.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/content/TeamEntries.java'
PROOF = '/root/C08TeamEntriesLoadProof'
OWNER = 'SourceContentRegistryRuntimeState.source_team_entries_load_state'
PREFIX = 'source_team_entries_load_state'
TESTS = ['test_c08_team_entries_load_registration', 'test_all_c08_team_entries_load_input_evidence_is_exact', 'test_team_entries_load_state', 'test_reference_graph_and_actual_c08_team_entries_load']
SLICE_SOURCES = ['core/src/mindustry/content/TeamEntries.java']
EXACT_EXPRS = ['        //more will be added later - do these need references?', '        //TODO', '        //new TeamEntry(Team.derelict);', '        //new TeamEntry(Team.sharded);', '        //new TeamEntry(Team.malis);', '        //new TeamEntry(Team.crux);']
JAVA_METHOD = 'TeamEntries.load()'
JAVA_CLASS = 'mindustry.content.TeamEntries'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['TeamEntries.load() Windows Godot proof -- debt in GOAL.md section 5: the N2885 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor no-op approved 2026-12-22 (draft C8-43 SLOT-B1): body is only comments (more will be added later, TODO, four commented-out new TeamEntry(...) lines for derelict/sharded/malis/crux), so load() is an absolute no-op -- ops and entries stay empty and error stays null on every call, idempotently. The generic declaration public static void load(){ is already owned by earlier load slices and is not re-claimed; only the six comment lines are claimed.', 'FREE-check at HEAD 5755fd17: java_method TeamEntries.load() 0-hit, prefix and bare-name 0-hit, comment literals unowned, registry stem and GD symbol source_team_entries_load_state 0-hit, planned files absent, N2885 free, ledger 2348 / registry 23372 before slice. Canonical-only (content/ source), mirror contracts untouched.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {}
    method_outputs = {
        'ops': a('Array', '        //more will be added later - do these need references?', 'Always empty: the no-op body performs no operation.'),
        'entries': a('Array', '        //new TeamEntry(Team.derelict);', 'Always empty: every TeamEntry construction is commented out.'),
        'error': a('Variant', '        //TODO', 'Always null: nothing in the body can throw.'),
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
