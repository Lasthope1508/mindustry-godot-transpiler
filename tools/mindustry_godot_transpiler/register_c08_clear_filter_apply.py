"""Register ClearFilter.apply(GenerateInput) (N2670, bundled).

ClearFilter.apply(GenerateInput) (ClearFilter.java:29-48) is one of
the five bundled methods of N2670 (batch C8-38,
C8-31 SLOT-B2, Tier B, canonical-only):
    public void apply(GenerateInput in){
        if(ignore != Blocks.air && (in.block == ignore || in.floor == ignore || in.overlay == ignore)) return;

        if(in.block == target || in.floor == target || (target.isOverlay() && in.overlay == target)){
            //special case: when air is the result, replace only the overlay or wall
            if(replace == Blocks.air){
                if(in.overlay == target){
                    in.overlay = Blocks.air;
                }else{
                    in.block = Blocks.air;
                }
            }else if(replace.isOverlay()){ //replace the best match based on type
                in.overlay = replace;
            }else if(replace.isFloor()){
                in.floor = replace;
            }else{
                in.block = replace;
            }
        }
    }
on `public class ClearFilter extends GenerateFilter{`
(ClearFilter.java:8).
Frame: blocks travel by name String (the options() precedent in
this file); "air" is Blocks.air; target.isOverlay() /
replace.isOverlay() / replace.isFloor() are live type tests, so
the frame carries them precomputed as bools -- GD only applies
the guard, the match and the type-routed replacement. The match
fires when the block OR the floor equals the target, or when the
target is an overlay and the overlay equals it. When the
replacement is air, the overlay is cleared only when it IS the
target, otherwise the block is cleared.
GD home: SourceGenerateFilterState.gd (EXISTING -- first of the
five N2670 apply() functions, appended at the end of the file in
draft order (Clear, Blend, Median, OreMedian, Mirror), after the
icon() family) (canonical-only -- ClearFilter lives in
maps/filters/, nothing mirrors into the type JSONs).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD 12e7d60f (2026-12-10)
that all five java_methods are 0-hit in the ledger
(whitespace-normalized), the distinctive body
literals are 0-hit in every slice's exact_exprs,
the registry has no sibling symbol for any of the
five filter apply methods and all five GD symbols
are 0-hit before this slice. The generic
`blocks.clear();` literal appears in N2128-N2130
/N2139 but belongs to UnitFactory/UnitAssembler
build methods, NOT MedianFilter -- not a twin.

Bundled-slice note: this script registers ONLY
ClearFilter.apply(GenerateInput). The four sibling
apply() methods have their own register scripts
and merge into the SAME N2670 ledger entry
(combined java_method / godot_owner / runtime_proof
joined with "; ", the N1800/N2585 precedent); the
merge is idempotent and order preserving, so the
scripts run in bundle order and any single run
leaves the entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/filters/ClearFilter.java'
PROOF = '/root/C08ClearFilterApplyProof'
OWNER = 'SourceGenerateFilterState.source_clear_filter_apply_state'
TESTS = ['test_c08_clear_filter_apply_registration', 'test_all_c08_clear_filter_apply_input_evidence_is_exact', 'test_clear_filter_apply_state', 'test_reference_graph_and_actual_c08_clear_filter_apply']
# The slice sources the N2670 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/maps/filters/ClearFilter.java',
]
DECL = '    public void apply(GenerateInput in){'
GUARD = '        if(ignore != Blocks.air && (in.block == ignore || in.floor == ignore || in.overlay == ignore)) return;'
MATCH = '        if(in.block == target || in.floor == target || (target.isOverlay() && in.overlay == target)){'
COMMENT = '            //special case: when air is the result, replace only the overlay or wall'
AIR = '            if(replace == Blocks.air){'
AIR_OVERLAY = '                if(in.overlay == target){'
AIR_OVERLAY_SET = '                    in.overlay = Blocks.air;'
AIR_BLOCK_SET = '                    in.block = Blocks.air;'
REPL_OVERLAY = '            }else if(replace.isOverlay()){ //replace the best match based on type'
REPL_OVERLAY_SET = '                in.overlay = replace;'
REPL_FLOOR = '            }else if(replace.isFloor()){'
REPL_FLOOR_SET = '                in.floor = replace;'
REPL_BLOCK_SET = '                in.block = replace;'
EXACT_EXPRS = [
    DECL,
    GUARD,
    MATCH,
    COMMENT,
    AIR,
    AIR_OVERLAY,
    AIR_OVERLAY_SET,
    AIR_BLOCK_SET,
    REPL_OVERLAY,
    REPL_OVERLAY_SET,
    REPL_FLOOR,
    REPL_FLOOR_SET,
    REPL_BLOCK_SET,
    'public class ClearFilter extends GenerateFilter{',
]
JAVA_METHOD = 'ClearFilter.apply(GenerateInput)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'ClearFilter.apply(GenerateInput) Windows Godot proof -- debt in GOAL.md section 5: the N2670 proof runs headless on Linux here and waits for a Windows Godot run.',
    'ClearFilter.apply(GenerateInput) is CLEAN, verified by the main thread (2026-12-10, HEAD 12e7d60f): java_method 0-hit (whitespace-normalized), the distinctive body literals 0-hit in ledger exact_exprs, the registry has no sibling symbol and the GD symbol is 0-hit. No twin-register needed.',
    'Frame (C8-31 SLOT-B2): blocks travel by name String; "air" is Blocks.air; target.isOverlay() / replace.isOverlay() / replace.isFloor() are live type tests precomputed as bools by the frame -- GD only applies the guard, the match and the type-routed replacement.',
    'Bundled-slice note: this script registers ONLY ClearFilter.apply(GenerateInput). The four sibling apply() methods have their own register scripts and merge into the SAME N2670 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'The match fires when the block OR the floor equals the target, or when the target is an overlay and the overlay equals it -- the floor/overlay disjuncts are load-bearing (a floor-only match still replaces). When replace is air, the overlay is cleared only when it IS the target, otherwise the block is cleared; a non-air replacement lands on the slot matching its own type.',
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
        'in_block': a('String', 'in.block == target', 'The input block name (ClearFilter.java:32): matched against the target, cleared to air when replace is air and the overlay is not the target.'),
        'in_floor': a('String', 'in.floor == target', 'The input floor name (ClearFilter.java:32): matched against the target alongside the block.'),
        'in_overlay': a('String', 'in.overlay == target', 'The input overlay name (ClearFilter.java:32): matched against the target only when the target is an overlay; cleared to air when replace is air and it is the target.'),
        'target': a('String', MATCH, 'The target block name to replace (ClearFilter.java:32): the match fires on block, floor, or overlay-when-target-is-overlay.'),
        'replace': a('String', AIR, 'The replacement block name (ClearFilter.java:34): "air" is the special case, otherwise it lands on the slot matching its own type.'),
        'ignore': a('String', GUARD, 'The ignored block name (ClearFilter.java:30): when it is not air and any input slot equals it, the tile is left unchanged.'),
        'target_is_overlay': a('bool', 'target.isOverlay()', 'Whether the target is an overlay (ClearFilter.java:32): precomputed by the frame, gates the overlay disjunct of the match.'),
        'replace_is_overlay': a('bool', 'replace.isOverlay()', 'Whether the replacement is an overlay (ClearFilter.java:39): precomputed by the frame, routes a non-air replacement to the overlay slot.'),
        'replace_is_floor': a('bool', 'replace.isFloor()', 'Whether the replacement is a floor (ClearFilter.java:41): precomputed by the frame, routes a non-air replacement to the floor slot.'),
    }
    method_outputs = {
        'block': a('String', 'in.block = Blocks.air;', 'The output block name (ClearFilter.java:36/44): air when replace is air and the overlay is not the target, the replacement when it is a plain block, else unchanged.'),
        'floor': a('String', 'in.floor = replace;', 'The output floor name (ClearFilter.java:42): the replacement when it is a floor, else unchanged.'),
        'overlay': a('String', 'in.overlay = replace;', 'The output overlay name (ClearFilter.java:35/40): air when replace is air and the overlay is the target, the replacement when it is an overlay, else unchanged.'),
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
        ('N2670', OWNER, 'source_clear_filter_apply_state', JAVA_FILE, 'mindustry.maps.filters.ClearFilter', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ClearFilter.apply(GenerateInput) state from ClearFilter.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ClearFilter.apply(GenerateInput) state from ClearFilter.java.'))
        all_names.extend(names)

    # The N2670 ledger entry is shared by the five bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2670', {})
    source_symbols.upsert_source_slice(GODOT, 'N2670', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.filters.ClearFilter'),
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
