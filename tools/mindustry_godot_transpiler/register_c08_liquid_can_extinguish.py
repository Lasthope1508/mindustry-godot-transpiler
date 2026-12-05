"""Register Liquid.canExtinguish() (N2587, bundled).

Liquid.canExtinguish() (Liquid.java:115-117) is one of
the two bundled methods of N2587 (batch C8-22
SLOT-B, plan doc §7.3 -- the whole Liquid pair
bundles into 1 slice number: same GD home, same
frame; N2587 ports canExtinguish + barColor):
    public boolean canExtinguish(){
        return flammability < 0.1f && temperature <= 0.5f;
    }
on `public class Liquid extends UnlockableContent
implements Senseable` (Liquid.java:20). A pure
predicate on two precomputed floats: flammability
(field `flammability`, Liquid.java:38) and
temperature (field `temperature = 0.5f`,
Liquid.java:40). Two input symbols
(flammability, temperature) + one result symbol
(can_extinguish).

NOT a twin-register: the distinctive body
literal `return flammability < 0.1f &&
temperature <= 0.5f;` is 0-hit in ledger
exact_exprs (main-thread verified). The generic
signature line `public boolean canExtinguish(){`
is not quoted by any other slice. One slice
source for the method itself: Liquid.java.

Bundled-slice note: this script registers ONLY
the Liquid canExtinguish. The other method
(barColor) has its own register script and merges
into the SAME N2587 ledger entry (combined
java_method / godot_owner / runtime_proof joined
with "; ", the N1800/N1999 precedent); the merge
is idempotent and order preserving, so the scripts
run in Java order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
LIQUID = 'core/src/mindustry/type/Liquid.java'
PROOF = '/root/C08LiquidCanExtinguishProof'
CAN_EXTINGUISH_OWNER = 'SourceContentRegistryRuntimeState.source_liquid_can_extinguish_state'
TESTS = ['test_c08_liquid_can_extinguish_registration', 'test_all_c08_liquid_can_extinguish_input_evidence_is_exact', 'test_liquid_can_extinguish_state', 'test_reference_graph_and_actual_c08_liquid_can_extinguish']
# The 1 slice source the N2587 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in this file.
SLICE_SOURCES = [
    'core/src/mindustry/type/Liquid.java',
]
FORMULA = '        return flammability < 0.1f && temperature <= 0.5f;'
EXACT_EXPRS = [
    '    public boolean canExtinguish(){',
    FORMULA,
    'public class Liquid extends UnlockableContent implements Senseable{',
]
JAVA_METHOD = 'Liquid.canExtinguish()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Liquid.canExtinguish() Windows Godot proof -- debt in GOAL.md section 5: the N2587 proof runs headless on Linux here and waits for a Windows Godot run.',
    'Liquid.canExtinguish() is CLEAN, verified by the main thread (2026-12-05), no twin-register needed: java_method `Liquid.canExtinguish()` is 0-hit, the body literal `return flammability < 0.1f && temperature <= 0.5f;` is 0-hit in ledger exact_exprs, and the registry has 0 `liquid_can_extinguish` symbols before this slice. No GD function computes the Liquid extinguish check yet.',
    'The other Liquid method of the N2587 bundle (Liquid.barColor()) is a separate GD function in the same slice, with its own register script -- this script ports ONLY the Liquid canExtinguish.',
    'N2581 deferred_exprs call Liquid.canExtinguish() (with barColor()) a "clean spare (draft §7) for later slices" -- that is a spare note, NOT a reservation: N2581 ports only getContentType() and holds no claim on this method. Liquid.isHidden() (N2583, same file) is already ported and is a different method (a field read, not the flammability/temperature predicate).',
    'The frame carries the two precomputed floats (flammability Liquid.java:38, temperature Liquid.java:40, default 0.5f) -- never the live Liquid. The two thresholds differ: flammability uses strict `< 0.1f` while temperature uses `<= 0.5f`. Java compares float32 values, GD compares doubles -- the proof pins values away from the ULP gap between the 0.1 double and 0.1f (0.099 / 0.101, never a value between them).',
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
    def a(typ, expr, rule, source=LIQUID, **extra):
        return backed(typ, source, expr, rule, **extra)

    can_extinguish_inputs = {
        'flammability': a('float', '    public float flammability;', 'The liquid flammability (Liquid.java:38, `public float flammability;`): 0-1, 0 is completely not flammable -- the precomputed float the `< 0.1f` threshold compares against.'),
        'temperature': a('float', '    public float temperature = 0.5f;', 'The liquid temperature (Liquid.java:40, `public float temperature = 0.5f;`): 0.5 is room temperature -- the precomputed float the `<= 0.5f` threshold compares against.'),
    }
    can_extinguish_outputs = {
        'can_extinguish': a('bool', FORMULA, 'Whether this liquid can extinguish fire (Liquid.java:115-117, `return flammability < 0.1f && temperature <= 0.5f;`): true exactly when flammability is below 0.1 AND temperature is at most 0.5 -- a real bool (TYPE_BOOL), not int 1.'),
    }
    return can_extinguish_inputs, can_extinguish_outputs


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
    can_extinguish_inputs, can_extinguish_outputs = definitions()

    entries = [
        ('N2587', CAN_EXTINGUISH_OWNER, 'source_liquid_can_extinguish_state', LIQUID, 'mindustry.type.Liquid', JAVA_METHOD, can_extinguish_inputs, can_extinguish_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            # Zero params: skip the input schema entirely (the
            # N2486/N2422 precedent) -- an empty keys object fails
            # state-schema validation.
            if not keys:
                continue
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Liquid.canExtinguish() state from Liquid.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Liquid.canExtinguish() state from Liquid.java.'))
        all_names.extend(names)

    # The N2587 ledger entry is shared by the two bundled
    # methods: merge this method's data into whatever the
    # sibling script already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2587', {})
    source_symbols.upsert_source_slice(GODOT, 'N2587', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), LIQUID),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.Liquid'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), CAN_EXTINGUISH_OWNER),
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
