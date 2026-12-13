"""ItemStack.equals(Object) register (N2746, bundled).

ItemStack.equals(Object) is one of the six bundled stack equals(Object) + Planet stats methods of N2746 (batch C8-54, C8-36 SLOT-B11, Tier B, MIRROR).
Frame (draft C8-36 SLOT-B11): stack is the {item, amount} Dictionary of the typed-equals frame (N2585); other is a kind-tagged descriptor {kind: item_stack, item, amount} -- any other kind, a missing kind, null or a non-Dictionary fails the Java instanceof leg; same_object is the precomputed this == o identity leg, checked first.

NOT a twin-register: java_method `ItemStack.equals(Object)` is 0-hit in
the ledger (exact, shorthand and raw-type forms) and the distinctive decl/body lines are 0-hit
in ledger exact_exprs (FREE-check at HEAD 0e0d0d08). One slice source
for the method itself: core/src/mindustry/type/ItemStack.java.

Bundled-slice note: this script registers ONLY
ItemStack.equals(Object). The other five methods of N2746 (LiquidStack.equals(Object); PayloadStack.equals(Object); Planet.saveStats(); Planet.clearStats(); Planet.applyDefaultRules(CampaignRules))
have their own register scripts and merge into the SAME
N2746 ledger entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order
preserving, so the scripts run in draft order. MIRROR: the bundle java_source contains /type/, so after all six register scripts run, the merged contract keyed by the "; "-joined godot_owner of ALL bundle owners is created manually (upsert_source_api_contract + shard rebuild, slices shard before contracts shard) -- it does not auto-generate from this script.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/ItemStack.java'
JAVA_CLASS = 'mindustry.type.ItemStack'
PROOF = '/root/C08ItemStackEqualsObjectProof'
OWNER = 'SourceContentRegistryRuntimeState.source_item_stack_equals_object_state'
PREFIX = 'source_item_stack_equals_object'
TESTS = ['test_c08_item_stack_equals_object_registration', 'test_all_c08_item_stack_equals_object_input_evidence_is_exact', 'test_item_stack_equals_object_state', 'test_reference_graph_and_actual_c08_item_stack_equals_object']
SLICE_SOURCES = ['core/src/mindustry/type/ItemStack.java']
EXACT_EXPRS = ['    public boolean equals(Object o){', '        return this == o || (o instanceof ItemStack stack && stack.amount == amount && item == stack.item);']
JAVA_METHOD = 'ItemStack.equals(Object)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['ItemStack.equals(Object) Windows Godot proof -- debt in GOAL.md section 5: the N2746 proof runs headless on Linux here and waits for a Windows Godot run.', 'ItemStack.equals(Object) is CLEAN, verified at HEAD 0e0d0d08: java_method `ItemStack.equals(Object)` is 0-hit in the ledger (exact, shorthand and raw-type forms), the distinctive decl/body lines are 0-hit in ledger exact_exprs, and the registry has 0 `source_item_stack_equals_object` symbols before this slice. No twin-register needed.', 'Frame (C8-36 SLOT-B11): stack is the {item, amount} Dictionary of the typed-equals frame (N2585); other is a kind-tagged descriptor {kind: item_stack, item, amount} -- any other kind, a missing kind, null or a non-Dictionary fails the Java instanceof leg; same_object is the precomputed this == o identity leg, checked first. GD returns the result in the Dictionary envelope and never mutates frame inputs. Stem by home convention source_item_stack_equals_object (draft stem item_stack_equals_object), home SourceContentRegistryRuntimeState.gd.', 'TRAP (instanceof): a PayloadStack descriptor carries the same item/amount fields and must not match -- the kind tag is what distinguishes the classes in the frame. The typed equals(ItemStack) overload (N2585) is a different method, is not called and its body is not quoted; the Java Object overload inlines the field comparison.', 'The other five methods of the N2746 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY ItemStack.equals(Object).', 'MIRROR: the bundle java_source contains /type/, so after all six register scripts run, the merged contract keyed by the "; "-joined godot_owner of ALL bundle owners is created manually (upsert_source_api_contract + shard rebuild, slices shard before contracts shard) -- it does not auto-generate from this script.']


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
        'stack': a('Dictionary', '        return this == o || (o instanceof ItemStack stack && stack.amount == amount && item == stack.item);', 'The receiver stack descriptor {item, amount}: item by content name, amount a real int.'),
        'other': a('Variant', '        return this == o || (o instanceof ItemStack stack && stack.amount == amount && item == stack.item);', 'The Object argument descriptor: kind-tagged {kind: item_stack, item, amount} for an ItemStack instance; any other kind, missing kind, null or non-Dictionary fails instanceof.'),
        'same_object': a('bool', '        return this == o || (o instanceof ItemStack stack && stack.amount == amount && item == stack.item);', 'The precomputed this == o identity leg, checked before instanceof.'),
    }
    method_outputs = {
        'equals': a('bool', '        return this == o || (o instanceof ItemStack stack && stack.amount == amount && item == stack.item);', 'Identity, or instanceof ItemStack with equal amount and item identity (by content name).'),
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
        ('N2746', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2746', {})
    source_symbols.upsert_source_slice(GODOT, 'N2746', dict(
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
