"""Register N3002 StatusEntry.set(StatusEffect effect, float time).

Exact StatusEntry.java:14-18 at2bdedfed25932ebf11330d3584092c50e2e26d96.
No dependencies: mutate only effect/time and return the identical receiver.
Signature and two distinctive assignments were0-hit before allocation;
generic `return this;` occurs in unrelated setters and is not a twin owner.
Full ten-field receiver model, eight untouched fields and extensions retained.
StatusEffect stays an opaque nullable reference: no allocation, deep clone,
clamp, expiry, time lookup, multiplier reset or live lifecycle is invented.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
SOURCE = 'core/src/mindustry/entities/units/StatusEntry.java'
PROOF = '/root/C08StatusEntrySetProof'
OWNER = 'SourceStatusEntryState.source_status_entry_set_state'
PREFIX = 'source_status_entry_set_state'
JAVA_METHOD = 'StatusEntry.set(StatusEffect effect, float time)'
TESTS = [
    'test_c08_status_entry_set_registration',
    'test_all_c08_status_entry_set_evidence_is_exact',
    'test_status_entry_set_full_receiver_and_return_this_contract',
    'test_reference_graph_and_actual_c08_status_entry_set',
]
EXACT_EXPRS = [
    '    public StatusEntry set(StatusEffect effect, float time){',
    '        this.effect = effect;',
    '        this.time = time;',
    '        return this;',
]
DEFERRED = [
    'Pure source-method state helper only. StatusEntry.java_method_set_0 remains null; generated dispatch, object allocation and real unit/status lifecycle wiring are deferred.',
    'StatusEffect is an opaque nullable existing reference. This setter does not implement StatusEffect constructors, behavior, catalog lookup, pooling, StatusComp apply/tick/expiry or VM/data family code.',
    'Receiver contract is a full source-valid ten-field StatusEntry frame, not a two-field projection. The helper updates only effect/time, preserves all eight other source fields and extension keys, and returns the exact same receiver through entry transport.',
    'Field initializers are not setter resets: damageTime, six multipliers and armorOverride are unchanged. Time is assigned with no clamp, conversion, decrement or arithmetic; proof values are Java-float-representable.',
    'Generic return-this syntax has unrelated ledger owners, but StatusEntry setter signature and distinctive effect/time assignments were unowned; no twin-register is needed.',
    'Actual Godot PASS on Linux OR Windows for this implementation suffices; no duplicate operating-system proof debt.',
]


def definitions():
    def a(typ, expr, rule, **extra):
        return backed(typ, SOURCE, expr, rule, **extra)

    dynamic = 'public float damageMultiplier = 1f, healthMultiplier = 1f, speedMultiplier = 1f, reloadMultiplier = 1f, buildSpeedMultiplier = 1f, dragMultiplier = 1f, armorOverride = -1f;'
    fields = {
        'effect': a('Variant', 'public StatusEffect effect;', 'Existing opaque nullable effect reference; replaced by exact supplied effect identity, not cloned or mutated.'),
        'time': a('float', 'public float time;', 'Existing duration; replaced by supplied time without clamp, conversion or arithmetic.'),
        'damageTime': a('float', 'public float damageTime;', 'Interval damage accumulator preserved verbatim; this setter does not reset it.'),
        'damageMultiplier': a('float', dynamic, 'Current damage multiplier preserved verbatim; the1f field initializer is not a setter reset.'),
        'healthMultiplier': a('float', dynamic, 'Current health multiplier preserved verbatim; no reset to initializer.'),
        'speedMultiplier': a('float', dynamic, 'Current speed multiplier preserved verbatim; no reset to initializer.'),
        'reloadMultiplier': a('float', dynamic, 'Current reload multiplier preserved verbatim; no reset to initializer.'),
        'buildSpeedMultiplier': a('float', dynamic, 'Current build-speed multiplier preserved verbatim; no reset to initializer.'),
        'dragMultiplier': a('float', dynamic, 'Current drag multiplier preserved verbatim; no reset to initializer.'),
        'armorOverride': a('float', dynamic, 'Current armor override preserved verbatim; the-1f initializer is not applied by set.'),
    }
    inputs = {
        'frame': a('Dictionary', 'public class StatusEntry{', 'Full source-valid ten-field mutable StatusEntry receiver plus permitted extension keys. Two assignments mutate this receiver; no reconstruction or default initialization.', schema='source_status_entry_frame'),
        'effect': a('Variant', 'this.effect = effect;', 'Supplied opaque nullable StatusEffect reference assigned verbatim; contents and identity are not cloned or modified.'),
        'time': a('float', 'this.time = time;', 'Supplied time assigned verbatim, including negative, zero or fractional values; no clamp or expiry logic.'),
    }
    outputs = {
        'entry': a('Dictionary', 'return this;', 'Transport envelope exposing the exact same mutable receiver identity, not a new StatusEntry allocation; alias references observe effect/time changes.', schema='source_status_entry_frame'),
    }
    return fields, inputs, outputs


def verify():
    source = (ROOT / 'mindustry-upstream' / SOURCE).read_text(encoding='utf-8')
    exprs = list(EXACT_EXPRS)
    for keys in definitions():
        exprs.extend(meta['java_expr'] for meta in keys.values())
    missing = [expr for expr in exprs if expr not in source]
    for expr in missing:
        print('MISSING: ' + expr)
    print('%d/%d exprs present' % (len(exprs) - len(missing), len(exprs)))
    return int(bool(missing))


def main():
    assert verify() == 0, 'Upstream evidence changed; do not register'
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    if 'N3002' in ledger:
        assert ledger['N3002']['java_method'] == JAVA_METHOD and ledger['N3002']['godot_owner'] == OWNER, 'N3002 belongs to another slice'
    fields, inputs, outputs = definitions()
    symbols = {}
    names = []
    for name, keys in [('source_status_entry_frame', fields), (PREFIX + '_input', inputs), (PREFIX + '_result', outputs)]:
        for field, meta in keys.items():
            meta['used_by'] = [OWNER]
            symbol = name + '.' + field
            names.append(symbol)
            symbols[symbol] = dict(status='source-backed', godot_owner=OWNER, godot_symbol=symbol, java_source=SOURCE, java_method=JAVA_METHOD, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
        source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=OWNER, source_slice='N3002', keys=keys, runtime_proof=PROOF, rule='Full StatusEntry receiver frame and exact two-assignment return-this state contract.'))
    source_symbols.upsert_source_api_contract(GODOT, OWNER, dict(status='active', source_slice='N3002', java_source=SOURCE, source_method=JAVA_METHOD, params=[dict(name=k, type=v['type'], schema=PREFIX + '_input.' + k) for k, v in inputs.items()], return_type='Dictionary', return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Full ten-field mutable StatusEntry receiver; set assigns effect/time and returns same this through entry envelope. Eight other fields/extensions stay unchanged. Generated/live status dispatch deferred.'))
    source_symbols.upsert_source_slice(GODOT, 'N3002', dict(status='done', java_source=SOURCE, java_class='mindustry.entities.units.StatusEntry', java_method=JAVA_METHOD, godot_owner=OWNER, exact_exprs=EXACT_EXPRS, source_symbols=names, tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))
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
            if OWNER in selected:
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
