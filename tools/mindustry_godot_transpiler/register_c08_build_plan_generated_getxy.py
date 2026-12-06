"""N3013: actual generated BuildPlan.getX/getY, same-receiver virtual calls."""
import json
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from mindustry_port.emitter import _build_plan_receiver_lines
from mindustry_port.java_ast import parse_java_file
from register_c08_build_plan_generated_copy import preserve_serialization

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
GENERATED = GODOT / 'src/generated'
PROOF = '/root/C08BuildPlanGeneratedGetxyProof'
TESTS = ['test_exact_single_virtual_call_and_float_abi', 'test_source_body_and_signature_drift_rejected',
         'test_regeneration_and_unrelated_bytes_preserved', 'test_native_fixtures_override_one_axis_only']


def main():
    path = ROOT / 'mindustry-upstream/core/src/mindustry/entities/units/BuildPlan.java'
    parsed = parse_java_file(path, ROOT / 'mindustry-upstream/core/src')
    parsed['_source_text'] = path.read_text(encoding='utf8')
    assert _build_plan_receiver_lines(parsed, parsed['types'][0])
    originals = {GENERATED / (name + '.json'): (GENERATED / (name + '.json')).read_text(encoding='utf8')
                 for name in ['source_symbol_registry', 'source_slice_ledger']}
    symbols = {}
    for axis, index, target in [('X', 15, 'drawx_9'), ('Y', 16, 'drawy_10')]:
        key = 'source_build_plan_get' + axis.lower() + '.generated_receiver'
        owner = 'BuildPlan.java_method_get' + axis + '_' + str(index)
        symbols[key] = dict(status='source-backed', source_slice='N3013', godot_owner=owner,
                            godot_symbol=key, java_source='core/src/mindustry/entities/units/BuildPlan.java',
                            java_method='BuildPlan.get' + axis + '()', java_expr='return draw' + axis.lower() + '();',
                            generated_owner=owner, generated_return_type='float', source_method_credit=1,
                            tests=TESTS, runtime_proof=PROOF,
                            rule='Zero source arguments; exactly one virtual self.java_method_' + target +
                            '() call on the current receiver. Preserve inherited one-axis overrides and source float result; no allocation, snapshot helper, formula duplication or new rounding.')
    source_symbols.upsert_source_symbols(GODOT, symbols)
    source_symbols.upsert_source_slice(GODOT, 'N3013', dict(
        status='done', java_source='core/src/mindustry/entities/units/BuildPlan.java',
        java_class='mindustry.entities.units.BuildPlan', java_method='BuildPlan.getX()/BuildPlan.getY()',
        godot_owner='BuildPlan.java_method_getX_15', generated_owners=[v['generated_owner'] for v in symbols.values()],
        source_method_credit=2, exact_exprs=['public float getX(){', 'return drawx();', 'public float getY(){', 'return drawy();'],
        source_symbols=list(symbols), tests=TESTS, runtime_proof=PROOF,
        rule='Actual generated getters dispatch virtually once on the same receiver. Complete pinned Java class guard; unchanged N3012 arithmetic and N3009 copy/defaults.',
        deferred_exprs=['No additional credit for N3012 drawx/drawy/Block.offset or N3009 copy/default allocation.',
                        'Generated samePos/set, parameterized constructors, interfaces and live world/rendering callers remain open.',
                        'Typed source-valid float overrides only; arbitrary Variant-returning overrides are outside Java ABI.',
                        'Actual Linux OR Windows Godot proof is sufficient; no second-platform duplicate obligation.']))
    manifest = json.loads((GENERATED / 'source_ssot_modules.json').read_text(encoding='utf8'))
    for name, module in manifest['modules'].items():
        if module.get('canonical_module') in ('registry', 'slice_ledger'):
            source_ssot.write_registered_json(GODOT, name, source_ssot.build_extension_shard(GODOT, name))
    for path, original in originals.items():
        preserve_serialization(path, original)


if __name__ == '__main__':
    main()
