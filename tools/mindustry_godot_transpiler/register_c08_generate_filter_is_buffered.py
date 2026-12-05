"""Register GenerateFilter.isBuffered() (N2591, bundled).

GenerateFilter.isBuffered() (GenerateFilter.java:97-99) is the
first of the five bundled methods of N2591
(batch C8-23 SLOT-A, the GenerateFilter
isBuffered family: the base returns false,
the four overrides return true):
    public boolean isBuffered(){
        return false;
    }
on `public abstract class GenerateFilter implements Cloneable, Serializable{` (GenerateFilter.java).
One line, returns the CONSTANT false (a
trivial-default: whether this filter needs a
read/write buffer). It takes no params, so no
input schema is upserted (the N2486/N2422
zero-param contract precedent:
`source_generate_filter_is_buffered_state_result`
exists with no `_input` schema). One new
result symbol: is_buffered.

NOT a twin-register: the decl+return pair is
empty -- no slice quotes `public boolean
isBuffered(){` (main-thread verified). The
body literal `return false;` is a generic
literal shared by many slices (77 slices quote
`return false;`, 58 quote `return true;`), NOT
a twin. One slice source for the method
itself: core/src/mindustry/maps/filters/GenerateFilter.java.

Bundled-slice note: this script registers ONLY
the GenerateFilter isBuffered flag. The other four
methods (BlendFilter, DistortFilter, MedianFilter, OreMedianFilter) have their own register
scripts and merge into the SAME N2591 ledger
entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the
N1800/N1999 precedent); the merge is
idempotent and order preserving, so the
scripts run in Java order and any single run
leaves the entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/filters/GenerateFilter.java'
PROOF = '/root/C08GenerateFilterIsBufferedProof'
OWNER = 'SourceGenerateFilterState.source_generate_filter_is_buffered_state'
TESTS = ['test_c08_generate_filter_is_buffered_registration', 'test_all_c08_generate_filter_is_buffered_input_evidence_is_exact', 'test_generate_filter_is_buffered_state', 'test_reference_graph_and_actual_c08_generate_filter_is_buffered']
# The 1 slice source the N2591 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/maps/filters/GenerateFilter.java',
]
FORMULA = '        return false;'
EXACT_EXPRS = [
    '    public boolean isBuffered(){',
    FORMULA,
    'public abstract class GenerateFilter implements Cloneable, Serializable{',
]
JAVA_METHOD = 'GenerateFilter.isBuffered()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'GenerateFilter.isBuffered() Windows Godot proof -- debt in GOAL.md section 5: the N2591 proof runs headless on Linux here and waits for a Windows Godot run.',
    'GenerateFilter.isBuffered() is CLEAN, verified by the main thread (2026-12-05), no twin-register needed: java_method `GenerateFilter.isBuffered()` is 0-hit, the decl+return pair is empty (no slice quotes `public boolean isBuffered(){`), the body literal `return false;` is a generic literal shared by many slices, and the registry has 0 `generate_filter_is_buffered` symbols before this slice. No GD function computes the GenerateFilter isBuffered flag yet.',
    'The other four isBuffered methods of the N2591 bundle (BlendFilter, DistortFilter, MedianFilter, OreMedianFilter) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the GenerateFilter isBuffered flag.',
    'GenerateFilter.isBuffered() is a trivial-default constant (`return false;`) -- the GD function takes no params (the N2486/N2422 zero-param precedent) and the proof pins the constant false as a real bool (TYPE_BOOL). Do not invent an input for it.',
    'The base default is false: a filter needs no read/write buffer unless it overrides isBuffered() (GenerateFilter.java:97-99); isBuffered() is read by GenerateFilter.apply() (GenerateFilter.java:22) to choose the buffered path -- a call-site, not a twin; apply() is NOT ported here.',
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

    # Zero params: GenerateFilter.isBuffered() takes no state -- no input schema
    # is registered (the N2486/N2422 precedent) -- an empty keys object fails
    # state-schema validation.
    is_buffered_inputs = {}
    is_buffered_outputs = {
        'is_buffered': a('bool', FORMULA, 'Whether this filter needs a read/write buffer (GenerateFilter.java:97-99, `return false;`): false exactly -- a trivial-default, a real bool (TYPE_BOOL), not int 0/1.'),
    }
    return is_buffered_inputs, is_buffered_outputs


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
    is_buffered_inputs, is_buffered_outputs = definitions()

    entries = [
        ('N2591', OWNER, 'source_generate_filter_is_buffered_state', JAVA_FILE, 'mindustry.maps.filters.GenerateFilter', JAVA_METHOD, is_buffered_inputs, is_buffered_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed GenerateFilter.isBuffered() state from GenerateFilter.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed GenerateFilter.isBuffered() state from GenerateFilter.java.'))
        all_names.extend(names)

    # The N2591 ledger entry is shared by the five bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2591', {})
    source_symbols.upsert_source_slice(GODOT, 'N2591', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.filters.GenerateFilter'),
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
