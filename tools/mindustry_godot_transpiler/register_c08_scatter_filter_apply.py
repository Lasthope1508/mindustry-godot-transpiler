"""ScatterFilter.apply(GenerateInput) register (N2872, bundled).

ScatterFilter.apply(GenerateInput) is one of the five methods of N2872 (research C8-42 SLOT-B5, Tier B, canonical-only): DistortFilter.apply(GenerateInput); MirrorFilter.mirror(int,int,Vec2,float,float,float,float); MirrorFilter.clipHalfLine(Vec2,float,float,float,float); ScatterFilter.apply(GenerateInput); SerpuloPlanetGenerator.getColor(Vec3,Color).
Frame/twin-register approved by Lasthope 2026-12-21. twin-register approved by Lasthope 2026-12-21: the generic apply decl line is an exact_expr of original owner N2670 and shared in.block/in.floor assignment lines are owned by N2785/N2748; none are re-claimed in N2872, distinctive ScatterFilter guard lines are claimed here.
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
JAVA_FILE = 'core/src/mindustry/maps/filters/ScatterFilter.java'
PROOF = '/root/C08ScatterFilterApplyProof'
OWNER = 'SourceGenerateFilterState.source_scatter_filter_apply_state'
PREFIX = 'source_scatter_filter_apply_state'
TESTS = ['test_c08_scatter_filter_apply_registration', 'test_all_c08_scatter_filter_apply_input_evidence_is_exact', 'test_scatter_filter_apply_state', 'test_reference_graph_and_actual_c08_scatter_filter_apply']
SLICE_SOURCES = ['core/src/mindustry/maps/filters/ScatterFilter.java']
EXACT_EXPRS = ['        if(block != Blocks.air && (in.floor == flooronto || flooronto == Blocks.air) && in.block == Blocks.air && chance(in.x, in.y) <= chance){', '            if(!block.isOverlay()){', '                in.overlay = block;', '        if(floor != Blocks.air && (in.floor == flooronto || flooronto == Blocks.air) && chance(in.x, in.y) <= chance){']
JAVA_METHOD = 'ScatterFilter.apply(GenerateInput)'
JAVA_CLASS = 'mindustry.maps.filters.ScatterFilter'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['ScatterFilter.apply(GenerateInput) Windows Godot proof -- debt in GOAL.md section 5: the N2872 proof runs headless on Linux here and waits for a Windows Godot run.', 'twin-register approved by Lasthope 2026-12-21: the generic apply decl line is an exact_expr of original owner N2670 and shared in.block/in.floor assignment lines are owned by N2785/N2748; none are re-claimed in N2872, distinctive ScatterFilter guard lines are claimed here.', 'Frame/twin-register approved by Lasthope 2026-12-21 (research C8-42 SLOT-B5, Tier B, canonical-only).', 'Bundled-slice note: the five N2872 methods (DistortFilter.apply(GenerateInput); MirrorFilter.mirror(int,int,Vec2,float,float,float,float); MirrorFilter.clipHalfLine(Vec2,float,float,float,float); ScatterFilter.apply(GenerateInput); SerpuloPlanetGenerator.getColor(Vec3,Color)) have their own register scripts merging into the SAME N2872 ledger entry; merge idempotent and order preserving. DistortFilter.apply has non-empty EXACT_EXPRS and registers first so the empty-exact twin methods can follow.', 'Canonical-only: bundle java_source (maps/filters, maps/planet) contains no /type/, so no merged contract is hand-added to the type JSONs.', 'Two independent legs with full short-circuit flags and chance ops; block leg requires input block air and routes overlay vs block, floor leg has no input-block guard and still runs after a block placement; chance comparison is <=, NaN fails.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'in_block': a('String', '    public void apply(GenerateInput in){', 'Input block name.'),
        'in_floor': a('String', '    public void apply(GenerateInput in){', 'Input floor name.'),
        'in_overlay': a('String', '    public void apply(GenerateInput in){', 'Input overlay name.'),
        'block': a('String', '        if(block != Blocks.air && (in.floor == flooronto || flooronto == Blocks.air) && in.block == Blocks.air && chance(in.x, in.y) <= chance){', 'Configured block name.'),
        'floor': a('String', '        if(floor != Blocks.air && (in.floor == flooronto || flooronto == Blocks.air) && chance(in.x, in.y) <= chance){', 'Configured floor name.'),
        'flooronto': a('String', '        if(block != Blocks.air && (in.floor == flooronto || flooronto == Blocks.air) && in.block == Blocks.air && chance(in.x, in.y) <= chance){', 'Required floor name, air means any.'),
        'block_is_overlay': a('bool', '            if(!block.isOverlay()){', 'block.isOverlay() precomputed.'),
        'chance_value': a('float', '        if(block != Blocks.air && (in.floor == flooronto || flooronto == Blocks.air) && in.block == Blocks.air && chance(in.x, in.y) <= chance){', 'Precomputed chance(in.x, in.y) result, same value on both calls.'),
        'chance': a('float', '        if(block != Blocks.air && (in.floor == flooronto || flooronto == Blocks.air) && in.block == Blocks.air && chance(in.x, in.y) <= chance){', 'Configured chance field; comparison is <=.'),
        'in_x': a('int', '        if(block != Blocks.air && (in.floor == flooronto || flooronto == Blocks.air) && in.block == Blocks.air && chance(in.x, in.y) <= chance){', 'Input x for chance.'),
        'in_y': a('int', '        if(block != Blocks.air && (in.floor == flooronto || flooronto == Blocks.air) && in.block == Blocks.air && chance(in.x, in.y) <= chance){', 'Input y for chance.')
    }
    method_outputs = {
        'block': a('String', '                in.block = block;', 'Block after the first leg.'),
        'floor': a('String', '            in.floor = floor;', 'Floor after the second leg.'),
        'overlay': a('String', '                in.overlay = block;', 'Overlay after the first leg.'),
        'block_branch': a('String', '            if(!block.isOverlay()){', 'none, block or overlay routing of the first leg.'),
        'floor_replaced': a('bool', '            in.floor = floor;', 'Whether the second leg replaced the floor.'),
        'chance_evaluated_first': a('bool', '        if(block != Blocks.air && (in.floor == flooronto || flooronto == Blocks.air) && in.block == Blocks.air && chance(in.x, in.y) <= chance){', 'Short-circuit: chance only after block/flooronto/input-block guards pass.'),
        'chance_evaluated_second': a('bool', '        if(floor != Blocks.air && (in.floor == flooronto || flooronto == Blocks.air) && chance(in.x, in.y) <= chance){', 'Short-circuit: chance only after floor/flooronto guards pass.'),
        'ops': a('Array', '        if(block != Blocks.air && (in.floor == flooronto || flooronto == Blocks.air) && in.block == Blocks.air && chance(in.x, in.y) <= chance){', 'Chance ops actually evaluated, in Java order.')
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
