"""Register Liquid.getContentType() (N2581, bundled).

Liquid.getContentType() (Liquid.java:189-191) is one of the
five bundled methods of N2581 (batch C8-19, plan doc §7.3 --
the whole getContentType() family bundles into 1-2 slice
numbers: same abstract decl, same GD home, same frame):
    @Override
    public ContentType getContentType(){
        return ContentType.liquid;
    }
on `public class Liquid extends UnlockableContent implements
Senseable` (Liquid.java:20). One line, returns the CONSTANT
enum ContentType.liquid. It takes no params, so no input
schema is upserted (the N2486/N2422 zero-param contract
precedent: `source_liquid_get_content_type_state_result`
exists with no `_input` schema). One new result symbol:
content_type.

The enum is modeled by its qualified Java name string
(the N1319/N2493 precedent: Block.getContentType()
`return ContentType.block;` is modeled as
"ContentType.block", TeamEntry.getContentType() as
"ContentType.team"). ContentType.liquid is the enum
constant with folderName "liquids" and contentClass
Liquid.class (ContentType.java:15, `liquid("liquids",
Liquid.class)`). The GD function lives in
SourceContentRegistryRuntimeState.gd, second of the five
N2581 functions in ordinal order (item=0 < liquid=4 <
status=5 < unit=6 < weather=7), after Item.

NOT a twin-register: the distinctive body literal
`return ContentType.liquid;` is 0-hit in ledger
exact_exprs (main-thread verified). The generic
signature line `public ContentType getContentType(){`
is shared with N1319 Block.getContentType
(`return ContentType.block;`) and N2493
TeamEntry.getContentType (`return ContentType.team;`)
-- a different class returning a different enum value,
a name collision only, not a twin (the decl+return
pair is empty for this method). One slice source:
Liquid.java.

Bundled-slice note: this script registers ONLY the
Liquid override. The other four overrides (Item,
StatusEffect, UnitType, Weather) have their own
register scripts and merge into the SAME N2581 ledger
entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order
preserving, so the scripts run in ordinal order and
any single run leaves the entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
LIQUID = 'core/src/mindustry/type/Liquid.java'
PROOF = '/root/C08LiquidGetContentTypeProof'
GET_CONTENT_TYPE_OWNER = 'SourceContentRegistryRuntimeState.source_liquid_get_content_type_state'
TESTS = ['test_c08_liquid_get_content_type_registration', 'test_all_c08_liquid_get_content_type_input_evidence_is_exact', 'test_liquid_get_content_type_state', 'test_reference_graph_and_actual_c08_liquid_get_content_type']
# The 1 slice source the N2581 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in this file.
SLICE_SOURCES = [
    'core/src/mindustry/type/Liquid.java',
]
FORMULA = '        return ContentType.liquid;'
EXACT_EXPRS = [
    '    public ContentType getContentType(){',
    FORMULA,
    'public class Liquid extends UnlockableContent implements Senseable{',
]
JAVA_METHOD = 'Liquid.getContentType()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Liquid.getContentType() Windows Godot proof -- debt in GOAL.md section 5: the N2581 proof runs headless on Linux here and waits for a Windows Godot run.',
    'Liquid.getContentType() is CLEAN, verified by the main thread (2026-12-04), no twin-register needed: java_method `Liquid.getContentType()` is 0-hit, the body literal `return ContentType.liquid;` is 0-hit in ledger exact_exprs, and the registry has 0 `liquid_get_content_type` symbols before this slice. The generic signature line `public ContentType getContentType(){` is shared with N1319 Block.getContentType (`return ContentType.block;`) and N2493 TeamEntry.getContentType (`return ContentType.team;`) -- a different class returning a different enum value, a name collision only, not a twin. No GD function computes the Liquid override yet.',
    'The other four getContentType() overrides of the N2581 bundle (Item, StatusEffect, UnitType, Weather) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the Liquid override.',
    'Liquid.canExtinguish() (Liquid.java:115-117), Liquid.barColor() (Liquid.java:119-121), Liquid.getAnimationFrame() (Liquid.java:106-108, uses live Time.time) and Liquid.willBoil() (Liquid.java:111-113, uses live Attribute.heat.env()) are NOT in this slice: canExtinguish/barColor are clean spares (draft §7) for later slices, getAnimationFrame/willBoil need live state; the hidden/flammability fields are not modelled here.',
    'The ContentType enum itself (ContentType.java:10-28, `liquid("liquids", Liquid.class)`) is NOT ported here as enum infra: getContentType returns the constant, modeled by its qualified Java name string "ContentType.liquid" (the N1319/N2493 precedent); the enum table, folderName "liquids" and contentClass Liquid.class belong to later slices.',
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

    # Zero params: getContentType() takes no state -- no input schema
    # is registered (the N2486/N2422 zero-param contract precedent).
    get_content_type_inputs = {}
    get_content_type_outputs = {
        'content_type': a('String', FORMULA, 'The content type of the liquid (Liquid.java:189-191, `return ContentType.liquid;`): the constant enum ContentType.liquid, modeled by its qualified Java name string (the N1319/N2493 precedent for Block.getContentType -> "ContentType.block"); ContentType.liquid is the enum constant with folderName "liquids" and contentClass Liquid.class (ContentType.java:15). It must NOT return a sibling value such as ContentType.block (N1319) or ContentType.item.'),
    }
    return get_content_type_inputs, get_content_type_outputs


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
    get_content_type_inputs, get_content_type_outputs = definitions()

    entries = [
        ('N2581', GET_CONTENT_TYPE_OWNER, 'source_liquid_get_content_type_state', LIQUID, 'mindustry.type.Liquid', JAVA_METHOD, get_content_type_inputs, get_content_type_outputs, True, 'Dictionary'),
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
                if suffix == 'result':
                    symbol = name + '.' + field
                    names.append(symbol)
                    symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Liquid.getContentType() state from Liquid.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Liquid.getContentType() state from Liquid.java.'))
        all_names.extend(names)

    # The N2581 ledger entry is shared by the five bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2581', {})
    source_symbols.upsert_source_slice(GODOT, 'N2581', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), LIQUID),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.Liquid'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), GET_CONTENT_TYPE_OWNER),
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
