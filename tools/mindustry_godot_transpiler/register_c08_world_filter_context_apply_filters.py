"""World.FilterContext.applyFilters register (N2749, bundled).

World.FilterContext.applyFilters() is one of the five bundled BaseGenerator + World area/filters methods of N2749 (batch C8-54, C8-36 SLOT-B14, Tier B, canonical-only).
Frame (draft C8-36 SLOT-B14): Descriptor frame: map.filters() as an Array of filter tokens carried by identity; GD emits the Java call sequence as an ops list in visited order -- per filter randomize(), input.begin(width(), height(), tiles.getn lambda), filter.apply(tiles, input). The abstract apply callee bodies are NOT ported or quoted (including the N2748 apply family); the getn lambda is never invoked by applyFilters itself. An empty filter list creates no GenerateInput and emits no ops.

NOT a twin-register: java_method `World.FilterContext.applyFilters()` is 0-hit in
the ledger (exact, shorthand and raw-type forms) and the distinctive decl/body lines are 0-hit
in ledger exact_exprs (FREE-check at HEAD d6e7d4f0). One slice source
for the method itself: core/src/mindustry/core/World.java.

Bundled-slice note: this script registers ONLY
World.FilterContext.applyFilters(). The other four methods of N2749 (BaseGenerator.pass(Cons<Tile>); BaseGenerator.set(Tile, Item); BaseGenerator.overlaps(int, int); World.checkMapArea(int, int, int, int); World.FilterContext.applyFilters())
have their own register scripts and merge into the SAME
N2749 ledger entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order
preserving, so the scripts run in draft order. Canonical-only:
bundle java_source contains no /type/, no merged type contract.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/World.java'
JAVA_CLASS = 'mindustry.core.World.FilterContext'
PROOF = '/root/C08WorldFilterContextApplyFiltersProof'
OWNER = 'SourceWorldState.source_world_filter_context_apply_filters_state'
PREFIX = 'source_world_filter_context_apply_filters'
TESTS = ['test_c08_world_filter_context_apply_filters_registration', 'test_all_c08_world_filter_context_apply_filters_input_evidence_is_exact', 'test_world_filter_context_apply_filters_state', 'test_reference_graph_and_actual_c08_world_filter_context_apply_filters']
SLICE_SOURCES = ['core/src/mindustry/core/World.java']
EXACT_EXPRS = ['        public void applyFilters(){', '            Seq<GenerateFilter> filters = map.filters();', '            if(!filters.isEmpty()){', '                GenerateInput input = new GenerateInput();', '                for(GenerateFilter filter : filters){', '                    filter.randomize();', '                    input.begin(width(), height(), (x, y) -> tiles.getn(x, y));', '                    filter.apply(tiles, input);']
JAVA_METHOD = 'World.FilterContext.applyFilters()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['World.FilterContext.applyFilters() Windows Godot proof -- debt in GOAL.md section 5: the N2749 proof runs headless on Linux here and waits for a Windows Godot run.', 'World.FilterContext.applyFilters() is CLEAN, verified at HEAD d6e7d4f0: java_method `World.FilterContext.applyFilters()` is 0-hit in the ledger (exact, shorthand and raw-type forms), the distinctive decl/body lines are 0-hit in ledger exact_exprs, and the registry has 0 `source_world_filter_context_apply_filters` symbols before this slice. No twin-register needed.', 'Frame (C8-36 SLOT-B14): Descriptor frame: map.filters() as an Array of filter tokens carried by identity; GD emits the Java call sequence as an ops list in visited order -- per filter randomize(), input.begin(width(), height(), tiles.getn lambda), filter.apply(tiles, input). The abstract apply callee bodies are NOT ported or quoted (including the N2748 apply family); the getn lambda is never invoked by applyFilters itself. An empty filter list creates no GenerateInput and emits no ops. GD returns the result in the Dictionary envelope and never mutates frame inputs. Stem by home convention source_world_filter_context_apply_filters (draft stem world_filter_context_apply_filters), home SourceWorldState.gd.', 'TRAP (empty + per-filter begin): empty filters skip input creation entirely; begin is re-called before EVERY filter apply with the same width()/height(), not once. The applyFilters(); call line is exact_expr of N2737 (FilterContext.end) -- call-line share only, the callee body was not quoted there, so this is not a twin-register.', 'The other four methods of the N2749 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY World.FilterContext.applyFilters().', 'Canonical-only: bundle java_source (maps/generators + core) contains no /type/, so no merged contract is hand-added to the type JSONs.']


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
        'filters': a('Array', '            Seq<GenerateFilter> filters = map.filters();', 'Filter tokens in map.filters() order, carried by identity.'),
        'width': a('int', '                    input.begin(width(), height(), (x, y) -> tiles.getn(x, y));', 'Outer width() passed to input.begin.'),
        'height': a('int', '                    input.begin(width(), height(), (x, y) -> tiles.getn(x, y));', 'Outer height() passed to input.begin.'),
    }
    method_outputs = {
        'ops': a('Array', '                    filter.randomize();', 'Ops list per filter: [randomize, filter], [begin, width, height], [apply, filter].'),
        'input_created': a('bool', '                GenerateInput input = new GenerateInput();', 'Whether the GenerateInput was created (filters non-empty).'),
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
        ('N2749', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2749', {})
    source_symbols.upsert_source_slice(GODOT, 'N2749', dict(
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
