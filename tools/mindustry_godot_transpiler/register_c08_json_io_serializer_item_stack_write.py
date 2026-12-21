"""JsonIO.write(Json,ItemStack,Class) [json_io_serializer_item_stack_write] register (N2870, bundled).

One of four methods of N2870 (research C8-42 SLOT-B3, Tier B, canonical-only -- io/ has no /type/ segment, no mirror contract).
Frame F2 JsonIO-string approved by Lasthope 2026-12-21 (research C8-42 SLOT-B3): anon Serializer<ItemStack> descriptor in JsonIO.apply; GD recreates semantics, callee results are descriptors; apply frame itself belongs to C1 slot. writeObjectStart runs before object.item deref, so null object leaves object-start op then NPE.
FREE-check at HEAD 64086345: java_method exact 0-hit (JsonIO.write prefix hits are other anon serializer types N2861-N2863, dedupe in joined field, stems/owners distinguish), decl+body literals free in exact_exprs (shared/generic lines owned elsewhere excluded), registry stem and GD symbol 0-hit, planned files absent, N2870 free. No shorthand-ported GD function, no twin.
Bundled-slice note: the four N2870 methods (JsonIO ItemStack write + SaveFileReader readChunkReads/readLegacyShortChunk/skipLegacyShortChunk) have their own register scripts merging into the SAME N2870 ledger entry (combined fields joined with '; '); merge idempotent and order preserving. GD homes SourceJsonIOState/SourceSaveIOState, Java order per function.
"""

import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/JsonIO.java'
PROOF = '/root/C08JsonIOSerializerItemStackWriteProof'
OWNER = 'SourceJsonIOState.source_json_io_serializer_item_stack_write_state'
TESTS = ['test_c08_json_io_serializer_item_stack_write_registration', 'test_all_c08_json_io_serializer_item_stack_write_input_evidence_is_exact', 'test_json_io_serializer_item_stack_write_state', 'test_reference_graph_and_actual_c08_json_io_serializer_item_stack_write']
SLICE_SOURCES = ['core/src/mindustry/io/JsonIO.java']
EXACT_EXPRS = ['            public void write(Json json, ItemStack object, Class knownType){', '                json.writeObjectStart();', '                json.writeValue("item", object.item);', '                json.writeValue("amount", object.amount);', '                json.writeObjectEnd();']
JAVA_METHOD = 'JsonIO.write(Json,ItemStack,Class)'
JAVA_CLASS = 'mindustry.io.JsonIO'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['JsonIO.write(Json,ItemStack,Class) [json_io_serializer_item_stack_write] Windows Godot proof -- debt in GOAL.md section 5: the N2870 proof runs headless on Linux here and waits for a Windows Godot run.', 'Frame F2 JsonIO-string approved by Lasthope 2026-12-21 (research C8-42 SLOT-B3): anon Serializer<ItemStack> descriptor in JsonIO.apply; GD recreates semantics, callee results are descriptors; apply frame itself belongs to C1 slot. writeObjectStart runs before object.item deref, so null object leaves object-start op then NPE.', 'Bundled-slice note: four N2870 methods merge into one ledger entry; each method has its own register/test/proof. Canonical-only: no mirror contract. Shared java_method/exact lines appear once in joined fields; stems/owners distinguish.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'object_present': a('bool', '                json.writeValue("item", object.item);', 'False derefs object.item after writeObjectStart, NPE.'),
        'item': a('Variant', '                json.writeValue("item", object.item);', 'object.item descriptor written under item key.'),
        'amount': a('int', '                json.writeValue("amount", object.amount);', 'object.amount written under amount key.'),
        'known_type': a('Variant', '            public void write(Json json, ItemStack object, Class knownType){', 'knownType unused.'),
    }
    method_outputs = {
        'ops': a('Array', '                json.writeObjectEnd();', 'Ordered write_object_start/write_value item/write_value amount/write_object_end ops.'),
        'written': a('Variant', '                json.writeValue("amount", object.amount);', 'Written item/amount dict, null on NPE.'),
        'error': a('String', '                json.writeValue("item", object.item);', 'NullPointerException when object null, else empty.'),
        'completed': a('bool', '                json.writeObjectEnd();', 'False on null-object NPE after object start.'),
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
        ('N2870', OWNER, 'source_json_io_serializer_item_stack_write_state', JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed JsonIO.write(Json,ItemStack,Class) [json_io_serializer_item_stack_write] state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed JsonIO.write(Json,ItemStack,Class) [json_io_serializer_item_stack_write] state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2870', {})
    source_symbols.upsert_source_slice(GODOT, 'N2870', dict(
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
