"""DistortFilter.apply(GenerateInput) register (N2872, bundled).

DistortFilter.apply(GenerateInput) is one of the five methods of N2872 (research C8-42 SLOT-B5, Tier B, canonical-only): DistortFilter.apply(GenerateInput); MirrorFilter.mirror(int,int,Vec2,float,float,float,float); MirrorFilter.clipHalfLine(Vec2,float,float,float,float); ScatterFilter.apply(GenerateInput); SerpuloPlanetGenerator.getColor(Vec3,Color).
Frame/twin-register approved by Lasthope 2026-12-21. twin-register approved by Lasthope 2026-12-21: the generic apply decl line is an exact_expr of original owner N2670 and is NOT re-claimed in N2872; the distinctive DistortFilter body lines are unowned and claimed here.
FREE-check at HEAD 92e95592: java_method exact/prefix 0-hit for all five B5 methods, body literals free except twin/shared-owned lines (N2670 apply decl + mirror/clip bodies, N2785/N2748 Scatter assignment lines, N2787 getColor decl/out.set), registry stems and GD symbols 0-hit, planned files absent, N2872 free, ledger 2335 / registry 23111 before slice.
Bundled-slice note: five register scripts merge into the SAME N2872 ledger entry (combined fields joined with '; '); merge idempotent and order preserving. DistortFilter.apply (non-empty exact) registers first.
Canonical-only: no /type/ in bundle java_source, no mirror contract.
GD home SourceGenerateFilterState, Java order within the home file.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/filters/DistortFilter.java'
PROOF = '/root/C08DistortFilterApplyProof'
OWNER = 'SourceGenerateFilterState.source_distort_filter_apply_state'
PREFIX = 'source_distort_filter_apply_state'
TESTS = ['test_c08_distort_filter_apply_registration', 'test_all_c08_distort_filter_apply_input_evidence_is_exact', 'test_distort_filter_apply_state', 'test_reference_graph_and_actual_c08_distort_filter_apply']
SLICE_SOURCES = ['core/src/mindustry/maps/filters/DistortFilter.java']
EXACT_EXPRS = ['        Tile tile = in.tile(in.x + noise(in, scl, mag) - mag / 2f, in.y + noise(1, in, scl, mag) - mag / 2f);', '        in.floor = tile.floor();', '        if(!tile.block().synthetic() && !in.block.synthetic()) in.block = tile.block();', '        in.overlay = tile.overlay();']
JAVA_METHOD = 'DistortFilter.apply(GenerateInput)'
JAVA_CLASS = 'mindustry.maps.filters.DistortFilter'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['DistortFilter.apply(GenerateInput) Windows Godot proof -- debt in GOAL.md section 5: the N2872 proof runs headless on Linux here and waits for a Windows Godot run.', 'twin-register approved by Lasthope 2026-12-21: the generic apply decl line is an exact_expr of original owner N2670 and is NOT re-claimed in N2872; the distinctive DistortFilter body lines are unowned and claimed here.', 'Frame/twin-register approved by Lasthope 2026-12-21 (research C8-42 SLOT-B5, Tier B, canonical-only).', 'Bundled-slice note: the five N2872 methods (DistortFilter.apply(GenerateInput); MirrorFilter.mirror(int,int,Vec2,float,float,float,float); MirrorFilter.clipHalfLine(Vec2,float,float,float,float); ScatterFilter.apply(GenerateInput); SerpuloPlanetGenerator.getColor(Vec3,Color)) have their own register scripts merging into the SAME N2872 ledger entry; merge idempotent and order preserving. DistortFilter.apply has non-empty EXACT_EXPRS and registers first so the empty-exact twin methods can follow.', 'Canonical-only: bundle java_source (maps/filters, maps/planet) contains no /type/, so no merged contract is hand-added to the type JSONs.', 'Descriptor frame: noise results precomputed (seed offsets 0 and 1 pinned in ops), grid supplies sampled tiles; sample truncates toward zero then clamps like GenerateInput.tile, floor/overlay always copy, block only when neither tile block nor input block is synthetic (short-circuit evaluated flag pinned).']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'in_block': a('String', '    public void apply(GenerateInput in){', 'Input block name.'),
        'in_floor': a('String', '    public void apply(GenerateInput in){', 'Input floor name.'),
        'in_overlay': a('String', '    public void apply(GenerateInput in){', 'Input overlay name.'),
        'in_block_synthetic': a('bool', '        if(!tile.block().synthetic() && !in.block.synthetic()) in.block = tile.block();', 'in.block.synthetic() precomputed; only evaluated when tile block is not synthetic.'),
        'in_x': a('int', '        Tile tile = in.tile(in.x + noise(in, scl, mag) - mag / 2f, in.y + noise(1, in, scl, mag) - mag / 2f);', 'Input x.'),
        'in_y': a('int', '        Tile tile = in.tile(in.x + noise(in, scl, mag) - mag / 2f, in.y + noise(1, in, scl, mag) - mag / 2f);', 'Input y.'),
        'scl': a('float', '        Tile tile = in.tile(in.x + noise(in, scl, mag) - mag / 2f, in.y + noise(1, in, scl, mag) - mag / 2f);', 'Noise scale field.'),
        'mag': a('float', '        Tile tile = in.tile(in.x + noise(in, scl, mag) - mag / 2f, in.y + noise(1, in, scl, mag) - mag / 2f);', 'Noise magnitude field; half is subtracted on both axes.'),
        'noise_x': a('float', '        Tile tile = in.tile(in.x + noise(in, scl, mag) - mag / 2f, in.y + noise(1, in, scl, mag) - mag / 2f);', 'Precomputed noise(in, scl, mag) result (seed offset 0).'),
        'noise_y': a('float', '        Tile tile = in.tile(in.x + noise(in, scl, mag) - mag / 2f, in.y + noise(1, in, scl, mag) - mag / 2f);', 'Precomputed noise(1, in, scl, mag) result (seed offset 1).'),
        'width': a('int', '        Tile tile = in.tile(in.x + noise(in, scl, mag) - mag / 2f, in.y + noise(1, in, scl, mag) - mag / 2f);', 'Map width for GenerateInput.tile clamping.'),
        'height': a('int', '        Tile tile = in.tile(in.x + noise(in, scl, mag) - mag / 2f, in.y + noise(1, in, scl, mag) - mag / 2f);', 'Map height for GenerateInput.tile clamping.'),
        'grid': a('Dictionary', '        Tile tile = in.tile(in.x + noise(in, scl, mag) - mag / 2f, in.y + noise(1, in, scl, mag) - mag / 2f);', 'Tiles keyed x,y with block/floor/overlay/block_synthetic; clamping already mirrors GenerateInput.tile.')
    }
    method_outputs = {
        'block': a('String', '        if(!tile.block().synthetic() && !in.block.synthetic()) in.block = tile.block();', 'Block after the synthetic guard.'),
        'floor': a('String', '        in.floor = tile.floor();', 'Floor always copied from the sampled tile.'),
        'overlay': a('String', '        in.overlay = tile.overlay();', 'Overlay always copied from the sampled tile.'),
        'sample_x': a('float', '        Tile tile = in.tile(in.x + noise(in, scl, mag) - mag / 2f, in.y + noise(1, in, scl, mag) - mag / 2f);', 'Float sample x before truncation/clamping.'),
        'sample_y': a('float', '        Tile tile = in.tile(in.x + noise(in, scl, mag) - mag / 2f, in.y + noise(1, in, scl, mag) - mag / 2f);', 'Float sample y before truncation/clamping.'),
        'tile_x': a('int', '        Tile tile = in.tile(in.x + noise(in, scl, mag) - mag / 2f, in.y + noise(1, in, scl, mag) - mag / 2f);', 'Truncated then clamped tile x.'),
        'tile_y': a('int', '        Tile tile = in.tile(in.x + noise(in, scl, mag) - mag / 2f, in.y + noise(1, in, scl, mag) - mag / 2f);', 'Truncated then clamped tile y.'),
        'block_replaced': a('bool', '        if(!tile.block().synthetic() && !in.block.synthetic()) in.block = tile.block();', 'Whether in.block was overwritten.'),
        'in_block_synthetic_evaluated': a('bool', '        if(!tile.block().synthetic() && !in.block.synthetic()) in.block = tile.block();', 'Short-circuit: false when tile block is synthetic.'),
        'ops': a('Array', '        Tile tile = in.tile(in.x + noise(in, scl, mag) - mag / 2f, in.y + noise(1, in, scl, mag) - mag / 2f);', 'Noise ops in Java order: seed offset 0 then 1.')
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
        ('N2872', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2872', {})
    source_symbols.upsert_source_slice(GODOT, 'N2872', dict(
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
