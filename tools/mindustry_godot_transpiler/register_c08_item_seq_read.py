"""ItemSeq.read(Json,JsonValue) register (N2817, bundled).

ItemSeq.read(Json,JsonValue) is one of the eleven bundled methods of N2817 (batch C8-68, research C8-40 SLOT-A2, Tier A, MIRROR).
Frame confirmed by main thread at numbering 2026-12-16: Json/entity descriptor (precedent N2803/N2807/N2812); ItemSeq.write/read are Json callee-result descriptors, NOT the F2 JsonIO body -- GD records the writeValue ops / getInt results, no live Json object is ported. Publishable/Content/UnlockableContent/StatusEffect/MapObjective defaults are empty hooks or constant defaults.
Descriptor ops in exact Java order; GD decides branch order and short-circuits.

NOT a twin-register: FREE-check 6 steps at HEAD 04710c4e (2026-12-16): java_method exact + prefix Class.method() 0-hit in the ledger (whitespace-normalized, `(` terminator, overload-aware; shorthand/raw forms checked), decl+body pair 0-hit in ledger exact_exprs, registry stem 0-hit, GD symbol 0-hit, planned files absent, N2817 free. No twin-register needed.

Bundled-slice note: this script registers ONLY ItemSeq.read(Json,JsonValue). The other ten methods of N2817 have their own register scripts and merge into the SAME N2817 ledger entry; scripts run in bundle order. MIRROR bundle: bundle java_source contains /type/ (Publishable, StatusEffect, ItemSeq), so after all eleven register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (including non-/type/ owners, N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/ItemSeq.java'
JAVA_CLASS = 'mindustry.type.ItemSeq'
PROOF = '/root/C08ItemSeqReadProof'
OWNER = 'SourceContentRegistryRuntimeState.source_item_seq_read_state'
PREFIX = 'source_item_seq_read_state'
TESTS = ['test_c08_item_seq_read_registration', 'test_all_c08_item_seq_read_input_evidence_is_exact', 'test_item_seq_read_state', 'test_reference_graph_and_actual_c08_item_seq_read']
SLICE_SOURCES = ['core/src/mindustry/type/ItemSeq.java']
EXACT_EXPRS = ['    public void read(Json json, JsonValue jsonData){', '        total = 0;', '            values[item.id] = jsonData.getInt(item.name, 0);', '            total += values[item.id];']
JAVA_METHOD = 'ItemSeq.read(Json,JsonValue)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['ItemSeq.read(Json,JsonValue) Windows Godot proof -- debt in GOAL.md section 5: the N2817 proof runs headless on Linux here and waits for a Windows Godot run.', 'ItemSeq.read(Json,JsonValue) is CLEAN, verified at HEAD 04710c4e: java_method exact + prefix Class.method() 0-hit in the ledger, decl+body pair 0-hit in exact_exprs, registry stem 0-hit, GD symbol 0-hit. No twin-register needed.', 'Frame confirmed by main thread at numbering 2026-12-16: Json/entity descriptor (precedent N2803/N2807/N2812); ItemSeq.write/read are Json callee-result descriptors, NOT the F2 JsonIO body -- GD records the writeValue ops / getInt results, no live Json object is ported. Publishable/Content/UnlockableContent/StatusEffect/MapObjective defaults are empty hooks or constant defaults.', 'The other methods of the N2817 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY ItemSeq.read(Json,JsonValue).', "MIRROR bundle: bundle java_source contains /type/ (Publishable, StatusEffect, ItemSeq), so after all eleven register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (including non-/type/ owners, N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'ItemSeq.read(Json,JsonValue) is a Json callee-result descriptor (NOT the F2 JsonIO body): total is reset to 0, then EVERY slot is overwritten with jsonData.getInt(item.name, 0) -- missing names read the default 0 (stale amounts never survive), unknown json keys are ignored, negative amounts lower the total. Decl line is shared with MapLocales.read(Json,JsonValue) (N2799), body lines 0-hit, no twin pair.']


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
        'item_names': a('Array', '            values[item.id] = jsonData.getInt(item.name, 0);', 'Item names in Vars.content.items() order.'),
        'json_values': a('Dictionary', '            values[item.id] = jsonData.getInt(item.name, 0);', 'JsonValue child ints by item name (getInt result descriptor).'),
    }
    method_outputs = {
        'values': a('Array', '            values[item.id] = jsonData.getInt(item.name, 0);', 'Every slot overwritten: getInt(name, 0), missing names read 0.'),
        'total': a('int', '            total += values[item.id];', 'total reset to 0 first, then sum of all slots (negatives count).'),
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
        ('N2817', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2817', {})
    source_symbols.upsert_source_slice(GODOT, 'N2817', dict(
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
