"""Register LiquidStack.mult(LiquidStack[], float) (N2625, bundled).

LiquidStack.mult(LiquidStack[], float) (LiquidStack.java:37-43) is the second of the six
bundled methods of N2625 (batch C8-28 SLOT-B4, Tier B,
plan doc section 7.3 -- the LiquidStack + PayloadStack
helpers bundle into 1 slice number: same GD home, same
frame; N2625 ports LiquidStack.set + LiquidStack.mult +
LiquidStack.with + LiquidStack.list + PayloadStack.with
+ PayloadStack.list):
        public static LiquidStack[] mult(LiquidStack[] stacks, float amount){
            LiquidStack[] copy = new LiquidStack[stacks.length];
            for(int i = 0; i < copy.length; i++){
                copy[i] = new LiquidStack(stacks[i].liquid, stacks[i].amount * amount);
            }
            return copy;
        }
on `public class LiquidStack implements Comparable<LiquidStack>{` (LiquidStack.java:7). A NEW array of fresh stack Dictionaries, each amount scaled by the factor with a PLAIN float multiplication -- NO rounding (unlike the ItemStack.mult of N2624, which uses arc Mathf.round on int amounts). Two input symbols (stacks, factor) + one result symbol (stacks).

NOT a twin-register: the distinctive body literal `copy[i] = new LiquidStack(stacks[i].liquid, stacks[i].amount * amount);` paired with the decl `public static LiquidStack[] mult(LiquidStack[] stacks, float amount){` is 0-hit in ledger exact_exprs (main-thread verified). The generic signature
line is not quoted by any other slice. One slice
source for the method itself: LiquidStack.java.

Bundled-slice note: this script registers ONLY
the LiquidStack.mult(LiquidStack[], float). The other five methods of the N2625 bundle (LiquidStack.set, LiquidStack.with, LiquidStack.list, PayloadStack.with, PayloadStack.list) have their own register scripts and merge into the SAME N2625 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the
N1800/N1999 precedent); the merge is idempotent
and order preserving, so the scripts run in
Java order and any single run leaves the entry
coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
LIQUID_STACK_MULT_JAVA = 'core/src/mindustry/type/LiquidStack.java'
PROOF = '/root/C08LiquidStackMultProof'
LIQUID_STACK_MULT_OWNER = 'SourceContentRegistryRuntimeState.source_liquid_stack_mult_state'
TESTS = ['test_c08_liquid_stack_mult_registration', 'test_all_c08_liquid_stack_mult_input_evidence_is_exact', 'test_liquid_stack_mult_state', 'test_reference_graph_and_actual_c08_liquid_stack_mult']
# The 1 slice source the N2625 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in this file.
SLICE_SOURCES = [
    'core/src/mindustry/type/LiquidStack.java',
]
FORMULA = '            copy[i] = new LiquidStack(stacks[i].liquid, stacks[i].amount * amount);'
EXACT_EXPRS = [
    '    public static LiquidStack[] mult(LiquidStack[] stacks, float amount){',
    FORMULA,
    'public class LiquidStack implements Comparable<LiquidStack>{',
]
JAVA_METHOD = 'LiquidStack.mult(LiquidStack[], float)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'LiquidStack.mult(LiquidStack[], float) Windows Godot proof -- debt in GOAL.md section 5: the N2625 proof runs headless on Linux here and waits for a Windows Godot run.',
    'LiquidStack.mult(LiquidStack[], float) is CLEAN, verified by the main thread (2026-12-08), no twin-register needed: java_method `LiquidStack.mult(LiquidStack[], float)` is 0-hit, the decl+formula pair (`public static LiquidStack[] mult(LiquidStack[] stacks, float amount){` + `copy[i] = new LiquidStack(stacks[i].liquid, stacks[i].amount * amount);`) is 0-hit in ledger exact_exprs, and the registry has 0 `source_liquid_stack_mult_state` symbols before this slice. No GD function scales a LiquidStack array yet.',
    'The other five LiquidStack/PayloadStack methods of the N2625 bundle (LiquidStack.set, LiquidStack.with, LiquidStack.list, PayloadStack.with, PayloadStack.list) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the LiquidStack mult.',
    'NO rounding: Java multiplies the float amounts and keeps the plain product (`stacks[i].amount * amount`), so GD keeps the float product verbatim -- do NOT copy the roundi frame of ItemStack.mult (N2624), which exists only because arc Mathf.round rounds int amounts (2.5 * 0.5 = 1.25 here, not 1). The factor is a real float; the scaled amounts are real floats (Dictionary equality in Godot 4 is type-strict), so the proof compares amounts with is_equal_approx. An empty input array returns an empty array. LiquidStack.equals(Object) (LiquidStack.java:67-71) is a DIFFERENT method -- NOT ported here.',
    'The mult builds a NEW array of fresh top-level Dictionaries from the input stacks (liquid name + float amount each) -- the input array is never mutated, because the frame carries values, not references (the shared Liquid reference of Java `new LiquidStack(stacks[i].liquid, ...)` is unobservable: content is unique by name).',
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
    def a(typ, expr, rule, source=LIQUID_STACK_MULT_JAVA, **extra):
        return backed(typ, source, expr, rule, **extra)

    LIQUID_STACK_MULT_inputs = {
        'stacks': a('Array', '    public static LiquidStack[] mult(LiquidStack[] stacks, float amount){', 'The stacks being scaled (LiquidStack.java:37, `public static LiquidStack[] mult(LiquidStack[] stacks, float amount){`): an Array of Dictionaries {"liquid": <name>, "amount": <float>} (the N2457/N2498 Dictionary model) -- the live LiquidStack[] is never carried into the frame.'),
        'factor': a('float', FORMULA, 'The scale factor (LiquidStack.java:40, `copy[i] = new LiquidStack(stacks[i].liquid, stacks[i].amount * amount);`): a real float multiplying every amount -- with NO rounding (the plain float product is kept verbatim).'),
    }
    LIQUID_STACK_MULT_outputs = {
        'stacks': a('Array', '        return copy;', 'The scaled stacks (LiquidStack.java:37-43, `return copy;`): a NEW Array of fresh Dictionaries {"liquid": <name>, "amount": <float>} with each amount scaled by the plain float product -- the input array is never mutated.'),
    }
    return LIQUID_STACK_MULT_inputs, LIQUID_STACK_MULT_outputs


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
    LIQUID_STACK_MULT_inputs, LIQUID_STACK_MULT_outputs = definitions()

    entries = [
        ('N2625', LIQUID_STACK_MULT_OWNER, 'source_liquid_stack_mult_state', LIQUID_STACK_MULT_JAVA, 'mindustry.type.LiquidStack', JAVA_METHOD, LIQUID_STACK_MULT_inputs, LIQUID_STACK_MULT_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed LiquidStack.mult(LiquidStack[], float) state from LiquidStack.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed LiquidStack.mult(LiquidStack[], float) state from LiquidStack.java.'))
        all_names.extend(names)

    # The N2625 ledger entry is shared by the six bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2625', {})
    source_symbols.upsert_source_slice(GODOT, 'N2625', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), LIQUID_STACK_MULT_JAVA),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.LiquidStack'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), LIQUID_STACK_MULT_OWNER),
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
