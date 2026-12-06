"""N3012 actual Block.offset plus generated BuildPlan.drawx/drawy, two methods.

Parent explicitly approves twin-register against N2330: its Drill slice quotes
BuildPlan signatures/drawx expression only as dependency evidence. This does
not modify/take over Drill, its helper, or its existing method credits.
"""
import hashlib
import json
from pathlib import Path
from javalang.tokenizer import tokenize
from mindustry_port import source_ssot, source_symbols
from mindustry_port.emitter import _block_offset_receiver_lines, _build_plan_receiver_lines
from mindustry_port.java_ast import parse_java_file
from register_c08_build_plan_generated_copy import preserve_serialization

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
GENERATED = GODOT / 'src/generated'
PROOF = '/root/C08BuildPlanGeneratedPositionProof'
TESTS = ['test_selective_regeneration_is_deterministic_and_checked_in', 'test_actual_receiver_field_and_typed_zero_source_arg_methods', 'test_every_unrelated_generated_byte_is_preserved', 'test_source_drift_is_rejected_before_selected_file_is_written', 'test_comments_whitespace_and_exact_source_selection', 'test_registration_has_two_methods_zero_field_credit_and_explicit_twin', 'test_pinned_integer_tile_constant_and_independent_native_oracle_matrix', 'test_reference_graph_and_actual_generated_position']


def main():
    for source, guard in [('mindustry/world/Block.java', _block_offset_receiver_lines), ('mindustry/entities/units/BuildPlan.java', _build_plan_receiver_lines)]:
        path = ROOT / 'mindustry-upstream/core/src' / source
        parsed = parse_java_file(path, ROOT / 'mindustry-upstream/core/src')
        parsed['_source_text'] = path.read_text(encoding='utf8')
        assert guard(parsed, parsed['types'][0])
    vars_source = (ROOT / 'mindustry-upstream/core/src/mindustry/Vars.java').read_text(encoding='utf8')
    digest = hashlib.sha256(json.dumps([t.value for t in tokenize(vars_source)], separators=(',', ':')).encode()).hexdigest()
    assert digest == '5fba85a1829e0b7c9634f18b2530c1d7fecd37fbc9f4ded131b75cc366430491'
    assert 'public static final int tilesize = 8;' in vars_source
    assert 'const TILESIZE := 8.0' in (GODOT / 'src/game/SourceWorldDefaults.gd').read_text(encoding='utf8')
    paths = [GENERATED / (name + '.json') for name in ['source_symbol_registry', 'source_slice_ledger']]
    originals = {p: p.read_text(encoding='utf8') for p in paths}
    common = dict(status='source-backed', source_slice='N3012', tests=TESTS, runtime_proof=PROOF)
    key = 'source_block_offset.generated_receiver'
    symbols = {key: dict(common, godot_owner='Block.offset', godot_symbol=key, java_source='core/src/mindustry/world/Block.java', java_method='Block.offset (field initializer)', java_expr='public float offset = 0f;', generated_owner='Block.offset', generated_field_type='float', generated_initial_value=0.0, field_method_credit=0, rule='Actual independent instance property initialized positive zero. Godot binary64 storage supports source-valid binary32 supplied values, not arbitrary-assignment Java narrowing. RefCounted fixture allocation is NOT Java Block(String name), super(name), initBuilding, init or afterPatch execution.')}
    for axis, index in [('x', 9), ('y', 10)]:
        key = 'source_build_plan_draw' + axis + '.generated_receiver'
        owner = 'BuildPlan.java_method_draw' + axis + '_' + str(index)
        symbols[key] = dict(common, godot_owner=owner, godot_symbol=key, java_source='core/src/mindustry/entities/units/BuildPlan.java', java_method='BuildPlan.draw' + axis + '()', java_expr='return ' + axis + '*tilesize + (block == null ? 0 : block.offset);', generated_owner=owner, generated_return_type='float', source_method_credit=1, generated_adapter_temporaries={'_java_int_product': 'source int32 coordinate*tilesize, masked and sign-restored before promotion', '_java_float_product': 'same source integer product converted separately to binary32 before source float addition'}, rule='Zero source arguments, actual current receiver coordinate and nullable Block.offset. Java int32 multiplication wraps BEFORE float32 conversion, then float32 addition. No caller frame, cached offset, constructor or live-world claim. Parent-approved N2330 dependency twin; no Drill takeover.')
    key = 'source_build_plan_position.tilesize_integer_adapter'
    symbols[key] = dict(common, godot_owner='BuildPlan.java_method_drawx_9', godot_symbol=key, java_source='core/src/mindustry/Vars.java', java_method='Vars.tilesize (field declaration)', java_expr='public static final int tilesize = 8;', canonical_symbol='block_init_clip_size.tilesize_field_expr', canonical_godot_constant='SourceWorldDefaults.TILESIZE', generated_expression='int(source_world_defaults.TILESIZE)', source_method_credit=0, rule='Reuse unchanged canonical value8.0 through explicit source-int adaptation BEFORE multiplication; pinned Vars declares final int8. No new gameplay constant or VM/core helper change.')
    source_symbols.upsert_source_symbols(GODOT, symbols)
    source_symbols.upsert_source_slice(GODOT, 'N3012', dict(status='done', java_source='core/src/mindustry/entities/units/BuildPlan.java', java_class='mindustry.entities.units.BuildPlan', java_method='BuildPlan.drawx()/BuildPlan.drawy()', godot_owner='BuildPlan.java_method_drawx_9', generated_owners=['BuildPlan.java_method_drawx_9', 'BuildPlan.java_method_drawy_10'], generated_fields=['Block.offset'], source_method_credit=2, field_method_credit=0, secondary_java_sources=['core/src/mindustry/world/Block.java', 'core/src/mindustry/Vars.java'], exact_exprs=['public float offset = 0f;', 'public static final int tilesize = 8;', 'public float drawx(){', 'return x*tilesize + (block == null ? 0 : block.offset);', 'public float drawy(){', 'return y*tilesize + (block == null ? 0 : block.offset);'], source_symbols=list(symbols), tests=TESTS, runtime_proof=PROOF, rule='Actual generated receiver behavior, int32-then-binary32 arithmetic; source field prerequisite0credit and two new BuildPlan methods. Complete pinned class token guards; preserve all other generated bytes.', deferred_exprs=['Parent-approved twin-register: N2330 owns Drill behavior and quotes BuildPlan drawx/drawy signatures/drawx expression as dependency evidence only. Do not edit/recredit/take over its Drill/helper work.', 'Block.offset storage is a narrow Windows generated world receiver prerequisite, not a transfer of historical Block helpers/VM families. Block(String name), superclass/content initialization, initBuilding, init/afterPatch offset assignments and all135 existing Block methods remain unchanged/open.', 'Source domain signed32 x/y and already binary32-representable offset including NaN, infinities, signedzero and subnormals. Typed Godot storage does not promise Java narrowing of arbitrary int64/double assignments; NaN output payload bits are not promised.', 'Generated _java_int_product/_java_float_product are local source-expression representation adapters, not persistent Java/gameplay state or extra method credit. Canonical SourceWorldDefaults remains unchanged.', 'BuildPlan getX/getY/samePos/set, parameterized constructors, world/renderer/interface/live-caller integration remain open. No projection Dictionary, malformed-block zero fallback, context suppression or fake constructor supplied.', 'Actual Godot Linux OR Windows native PASS suffices; no second-platform duplicate debt.']))
    manifest = json.loads((GENERATED / 'source_ssot_modules.json').read_text(encoding='utf8'))
    for name, module in manifest['modules'].items():
        if module.get('canonical_module') in ('registry', 'slice_ledger'):
            source_ssot.write_registered_json(GODOT, name, source_ssot.build_extension_shard(GODOT, name))
    for path, original in originals.items():
        preserve_serialization(path, original)


if __name__ == '__main__':
    main()
