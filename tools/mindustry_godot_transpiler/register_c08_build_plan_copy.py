"""Register N3000 BuildPlan.samePos(BuildPlan other) + copy() bundle.

Java83-85 and111-123 at upstream2bdedfed25932ebf11330d3584092c50e2e26d96.
The class has no prior source owner; exact signatures and all distinctive
body literals were0-hit before allocation. This is not a twin-register.
copy() is a selective shallow copy, not clone(): precisely nine assignments,
new instance defaults for stuck/cachedValid/worldContext, shared block/config.
No generated dispatch, live BuildPlan allocation or full lifecycle is claimed.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
SOURCE = 'core/src/mindustry/entities/units/BuildPlan.java'
PROOF = '/root/C08BuildPlanCopyProof'
SAME_POS_OWNER = 'SourceBuildPlanState.source_build_plan_same_pos_state'
COPY_OWNER = 'SourceBuildPlanState.source_build_plan_copy_state'
JAVA_METHOD = 'BuildPlan.samePos(BuildPlan other)/BuildPlan.copy()'
TESTS = [
    'test_c08_build_plan_copy_registration',
    'test_all_c08_build_plan_copy_evidence_is_exact',
    'test_build_plan_copy_contracts_register_shallow_shape',
    'test_reference_graph_and_actual_c08_build_plan_copy',
]
EXACT_EXPRS = [
    '    public boolean samePos(BuildPlan other){',
    '        return x == other.x && y == other.y;',
    '    public BuildPlan copy(){',
    '        BuildPlan copy = new BuildPlan();',
    '        copy.x = x;', '        copy.y = y;',
    '        copy.rotation = rotation;', '        copy.block = block;',
    '        copy.breaking = breaking;', '        copy.config = config;',
    '        copy.progress = progress;', '        copy.initialized = initialized;',
    '        copy.animScale = animScale;', '        return copy;',
]
DEFERRED = [
    'Pure Dictionary frame helpers only. Generated BuildPlan.java_method_samePos_3 and java_method_copy_6 remain null; generated dispatch and live-world BuildPlan integration require later source-backed slices.',
    'BuildPlan.set, constructors with parameters, pointConfig, bounds, drawx/drawy, isDone, tile/build, hitbox, getX/getY and toString are outside this bundle. No World, Block or VM-family GD owner is changed.',
    'copy() is selective and shallow: no config/block deep clone, no copying source stuck/cachedValid/worldContext or unrelated keys. Java28 boolean declaration supplies false defaults, Java30 supplies worldContext=true.',
    'samePos requires non-null source-valid coordinate frames; Java83-85 defines no null other guard. No fabricated null success, coordinate defaults, clamps or distance checks.',
    'Actual Godot PASS on Linux OR Windows for this implementation is sufficient; no second-platform debt is created.',
]


def definitions():
    def a(typ, expr, rule, **extra):
        return backed(typ, SOURCE, expr, rule, **extra)

    fields = {
        'x': a('int', 'public int x, y, rotation;', 'Own tile x coordinate, assigned unchanged into copy.x.'),
        'y': a('int', 'public int x, y, rotation;', 'Own tile y coordinate, assigned unchanged into copy.y.'),
        'rotation': a('int', 'public int x, y, rotation;', 'Rotation value copied unchanged; samePos ignores it.'),
        'block': a('Variant', 'public @Nullable Block block;', 'Nullable Block identity; shared reference in the copy, never cloned.'),
        'breaking': a('bool', 'public boolean breaking;', 'Break-plan flag copied unchanged, including false.'),
        'config': a('Variant', 'public Object config;', 'Nullable configuration identity; shared reference in the copy, never deep-cloned.'),
        'progress': a('float', 'public float progress;', 'Last construction progress copied unchanged; no clamp.'),
        'initialized': a('bool', 'public boolean initialized, stuck, cachedValid;', 'Initialized flag is explicitly copied.'),
        'stuck': a('bool', 'public boolean initialized, stuck, cachedValid;', 'Not assigned by copy(); fresh Java boolean field remains false, independent of source.'),
        'cachedValid': a('bool', 'public boolean initialized, stuck, cachedValid;', 'Not assigned by copy(); fresh Java boolean field remains false, independent of source.'),
        'worldContext': a('bool', 'public boolean worldContext = true;', 'Not assigned by copy(); explicit new-instance initializer remains true, independent of source.'),
        'animScale': a('float', 'public float animScale = 0f;', 'Visual scale is explicitly copied, including zero; no extra rendering behavior.'),
    }
    coordinates = {key: dict(fields[key]) for key in ('x', 'y')}
    copy_input_frame = {key: dict(fields[key]) for key in ('x', 'y', 'rotation', 'block', 'breaking', 'config', 'progress', 'initialized', 'animScale')}
    same_inputs = {
        'frame': a('Dictionary', 'public boolean samePos(BuildPlan other){', 'Current BuildPlan coordinate projection; exactly required x/y, no implicit defaults.', schema='source_build_plan_coordinates'),
        'other': a('Dictionary', 'public boolean samePos(BuildPlan other){', 'Other non-null BuildPlan coordinate projection; exactly x/y are read.', schema='source_build_plan_coordinates'),
    }
    same_outputs = {
        'same_pos': a('bool', 'return x == other.x && y == other.y;', 'True exactly when both tile coordinates match; ignores all other fields.'),
    }
    copy_inputs = {
        'frame': a('Dictionary', 'public BuildPlan copy(){', 'Current BuildPlan projection containing the nine assigned fields. Omitted source-only keys are never read; block/config are reference values.', schema='source_build_plan_copy_input_frame'),
    }
    copy_outputs = {
        'copy': a('Dictionary', 'BuildPlan copy = new BuildPlan();', 'New top-level frame with nine assigned values plus new-instance stuck=false, cachedValid=false, worldContext=true. Shares block/config references.', schema='source_build_plan_frame'),
    }
    return fields, coordinates, copy_input_frame, same_inputs, same_outputs, copy_inputs, copy_outputs


def verify():
    text = (ROOT / 'mindustry-upstream' / SOURCE).read_text(encoding='utf-8')
    exprs = list(EXACT_EXPRS)
    for keys in definitions():
        exprs.extend(meta['java_expr'] for meta in keys.values())
    missing = [expr for expr in exprs if expr not in text]
    for expr in missing:
        print('MISSING: ' + expr)
    print('%d/%d exprs present' % (len(exprs) - len(missing), len(exprs)))
    return int(bool(missing))


def main():
    assert verify() == 0, 'Upstream evidence changed; do not register'
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    if 'N3000' in ledger:
        assert ledger['N3000']['java_method'] == JAVA_METHOD and ledger['N3000']['godot_owner'] == SAME_POS_OWNER, 'N3000 already owned by another slice'
    fields, coordinates, copy_input_frame, same_inputs, same_outputs, copy_inputs, copy_outputs = definitions()
    definitions_by_owner = [
        (SAME_POS_OWNER, 'source_build_plan_same_pos_state', 'BuildPlan.samePos(BuildPlan other)', same_inputs, same_outputs),
        (COPY_OWNER, 'source_build_plan_copy_state', 'BuildPlan.copy()', copy_inputs, copy_outputs),
    ]
    symbols = {}
    names = []

    def schema(name, owner, method, keys):
        for field, meta in keys.items():
            meta['used_by'] = [owner]
            symbol = name + '.' + field
            names.append(symbol)
            symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=SOURCE, java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
        source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice='N3000', keys=keys, runtime_proof=PROOF, rule='Source-backed BuildPlan field frame and selective shallow-copy semantics.'))

    schema('source_build_plan_frame', COPY_OWNER, 'BuildPlan.copy()', fields)
    schema('source_build_plan_coordinates', SAME_POS_OWNER, 'BuildPlan.samePos(BuildPlan other)', coordinates)
    schema('source_build_plan_copy_input_frame', COPY_OWNER, 'BuildPlan.copy()', copy_input_frame)
    for owner, prefix, method, inputs, outputs in definitions_by_owner:
        schema(prefix + '_input', owner, method, inputs)
        schema(prefix + '_result', owner, method, outputs)
        source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice='N3000', java_source=SOURCE, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type='Dictionary', return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Pure BuildPlan state helper; source-valid frame required. Generated and live-world dispatch are deferred.'))
    source_symbols.upsert_source_slice(GODOT, 'N3000', dict(status='done', java_source=SOURCE, java_class='mindustry.entities.units.BuildPlan', java_method=JAVA_METHOD, godot_owner=SAME_POS_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=names, tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))
    source_symbols.upsert_source_symbols(GODOT, symbols)
    # Audit discovery can reorder equivalent existing sourceFunctions across
    # hosts. Keep canonical order when the recomputation has identical content.
    audit_path = GODOT / 'src/generated/source_symbol_audit_report.json'
    audit_before = audit_path.read_bytes()
    audit_after = source_symbols.write_source_symbol_audit_report(GODOT)
    previous = json.loads(audit_before)
    def audit_content(value):
        value = dict(value)
        value['sourceFunctions'] = sorted(value.get('sourceFunctions', []), key=lambda entry: json.dumps(entry, sort_keys=True))
        return value
    if audit_content(previous) == audit_content(audit_after):
        audit_path.write_bytes(audit_before)
    manifest = json.loads((GODOT / 'src/generated/source_ssot_modules.json').read_text(encoding='utf-8'))
    modules = manifest['modules']
    new_owners = {SAME_POS_OWNER, COPY_OWNER}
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
