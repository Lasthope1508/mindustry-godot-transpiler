"""Register N3007 UnitCommand/UnitStance.getContentType cluster.
One two-method cluster using semicolon source/class/method/owner convention
(N2581/N2582); separate owned Windows family files, no VM family edits.
Three expected static REDs retained before implementation/registration.
Exact qualified enum name String representation follows N1319/N2493; no
ordinal, enum infrastructure, UI/controller state or live dispatch claimed.
"""
import json
import sys
from pathlib import Path
from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
PROOF = '/root/C08AiContentTypesProof'
ROWS = [
    ('UnitCommand', 'SourceUnitCommandState.source_unit_command_get_content_type_state', 'source_unit_command_get_content_type_state_result', 'ContentType.unitCommand'),
    ('UnitStance', 'SourceUnitStanceState.source_unit_stance_get_content_type_state', 'source_unit_stance_get_content_type_state_result', 'ContentType.unitStance'),
]
OWNERS = [row[1] for row in ROWS]
JAVA_METHOD = '; '.join(row[0] + '.getContentType()' for row in ROWS)
TESTS = [
    'test_c08_ai_content_types_registration',
    'test_all_c08_ai_content_types_evidence_is_exact',
    'test_ai_content_types_no_input_exact_string_contracts',
    'test_reference_graph_and_actual_c08_ai_content_types',
]
EXACT_EXPRS = [
    '    public ContentType getContentType(){',
    '        return ContentType.unitCommand;',
    '        return ContentType.unitStance;',
]
DEFERRED = [
    'Two distinct AI class overrides in one allocated cluster. Generic getContentType signature matches other classes, but distinctive unitCommand/unitStance return bodies were unowned; no twin registration required. Cluster metadata follows existing semicolon convention N2581/N2582.',
    'Java ContentType constants are represented by exact qualified Java name String, per N1319/N2493; not ordinals, folderName, class objects, fabricated enums or bare display names. ContentType infrastructure itself is not re-ported.',
    'Only no-input getContentType source behavior is implemented in separate Windows SourceUnitCommandState/SourceUnitStanceState families. No VM SourceContentRegistryRuntimeState or another owner/file is modified.',
    'Constructors, UnitCommand controllers/loadAll/UI, UnitStance compatibility/init/loadAll, inherited content lifecycle and generated/live dispatch are deferred. Stateless helper proof does not claim full AI/gameplay parity.',
    'content_type is an explicit one-key primitive result transport, not new Java instance state. Caller transport mutations do not alter the qualified source constant.',
    'Actual Godot PASS on Linux OR Windows for this implementation suffices; no duplicate second-platform proof debt.',
]


def source_for(cls):
    return 'core/src/mindustry/ai/' + cls + '.java'


def value_for(row):
    cls, owner, schema, constant = row
    return backed('String', source_for(cls), 'return ' + constant + ';', 'Exact qualified Java enum constant name String ' + constant + '; representation follows N1319/N2493, not ordinal/folderName/class data. No instance state is required.')


def verify():
    missing = []
    total = 0
    for row in ROWS:
        cls, owner, schema, constant = row
        text = (ROOT / 'mindustry-upstream' / source_for(cls)).read_text(encoding='utf-8')
        for expr in ['public ContentType getContentType(){', 'return ' + constant + ';']:
            total += 1
            if expr not in text:
                missing.append((source_for(cls), expr))
    enum_source = 'core/src/mindustry/ctype/ContentType.java'
    text = (ROOT / 'mindustry-upstream' / enum_source).read_text(encoding='utf-8')
    for expr in ['unitCommand("unitCommands", UnitCommand.class),', 'unitStance("unitStances", UnitStance.class);']:
        total += 1
        if expr not in text:
            missing.append((enum_source, expr))
    for source, expr in missing:
        print('MISSING: %s: %s' % (source, expr))
    print('%d/%d exprs present' % (total - len(missing), total))
    return int(bool(missing))


def main():
    assert verify() == 0, 'Upstream source evidence changed'
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    if 'N3007' in ledger:
        assert ledger['N3007']['java_method'] == JAVA_METHOD and ledger['N3007']['godot_owner'] == '; '.join(OWNERS), 'N3007 already owned by another slice'
    symbols = {}
    names = []
    for row in ROWS:
        cls, owner, schema, constant = row
        value = value_for(row)
        value['used_by'] = [owner]
        symbol = schema + '.content_type'
        names.append(symbol)
        symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=source_for(cls), java_method=cls + '.getContentType()', java_expr=value['java_expr'], rule=value['rule'], tests=TESTS, runtime_proof=PROOF)
        source_symbols.upsert_source_state_schema(GODOT, schema, dict(status='active', owner=owner, source_slice='N3007', keys={'content_type': value}, runtime_proof=PROOF, rule='No-input source method result, exact qualified Java ContentType constant String.'))
        source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice='N3007', java_source=source_for(cls), source_method=cls + '.getContentType()', params=[], return_type='Dictionary', return_keys=['content_type'], tests=TESTS, runtime_proof=PROOF, rule='No-input stateless source constant getter; qualified Java enum name String in one-key transport. Generated/live class dispatch deferred.'))
    source_symbols.upsert_source_slice(GODOT, 'N3007', dict(status='done', java_source='; '.join(source_for(row[0]) for row in ROWS), java_class='; '.join('mindustry.ai.' + row[0] for row in ROWS), java_method=JAVA_METHOD, godot_owner='; '.join(OWNERS), exact_exprs=EXACT_EXPRS, source_symbols=names, tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))
    source_symbols.upsert_source_symbols(GODOT, symbols)
    audit_path = GODOT / 'src/generated/source_symbol_audit_report.json'
    audit_before = audit_path.read_bytes()
    audit_after = source_symbols.write_source_symbol_audit_report(GODOT)
    previous = json.loads(audit_before)
    def audit_content(value):
        value = dict(value)
        value['sourceFunctions'] = sorted(value.get('sourceFunctions', []), key=lambda entry: json.dumps(entry, sort_keys=True))
        return value
    if audit_content(previous) == audit_content(audit_after):
        audit_path.write_bytes(audit_before)
    manifest = json.loads((GODOT / 'src/generated/source_ssot_modules.json').read_text(encoding='utf-8'))
    modules = manifest['modules']
    for name, module in modules.items():
        if module.get('canonical_module') == 'api_contracts':
            selected = source_ssot.build_extension_shard(GODOT, name)[module['root_key']]
            if set(OWNERS).intersection(selected):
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
