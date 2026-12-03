"""Register N3003: BuildPlan.set(int x,int y,int rotation,Block block).

Parent allocated N3003 after refreshed six-step checks and recorded
three expected static RED failures before this registration/helper was applied. Source BuildPlan.java133-140.
Continuation of own N3000 family; common assignments/return-this in other
classes are generic syntax, not twin ownership. Reuse N1360 facade; do not
copy or register Block.planRotation formula as a new implementation.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
SLICE = 'N3003'
SOURCE = 'core/src/mindustry/entities/units/BuildPlan.java'
BLOCK = 'core/src/mindustry/world/Block.java'
OWNER = 'SourceBuildPlanState.source_build_plan_set_state'
PREFIX = 'source_build_plan_set_state'
PROOF = '/root/C08BuildPlanSetProof'
JAVA_METHOD = 'BuildPlan.set(int x, int y, int rotation, Block block)'
TESTS = [
    'test_c08_build_plan_set_registration',
    'test_all_c08_build_plan_set_evidence_is_exact',
    'test_build_plan_set_nullable_block_and_existing_frame_contract',
    'test_reference_graph_and_actual_c08_build_plan_set',
]
EXACT_EXPRS = [
    '    public BuildPlan set(int x, int y, int rotation, Block block){',
    '        this.x = x;', '        this.y = y;',
    '        if(block != null) this.rotation = block.planRotation(rotation);',
    '        this.block = block;', '        this.breaking = false;',
    '        return this;',
]
DEFERRED = [
    'Own N3000 BuildPlan family continuation approved by parent preflight. Distinctive set signature, nullable planRotation condition and breaking=false assignment are unowned; generic x/y/block assignments and return-this syntax have unrelated owners and do not require twin registration.',
    'Pure helper-only boundary. Generated BuildPlan.java_method_set_8 dispatch, parameterized constructors, live-world planning and full lifecycle are deferred. No PortGame, existing callee or VM-family file is changed.',
    'Existing source_build_plan_frame is reused by name/type only for a full twelve-field receiver. N3000 copy-specific defaults do NOT apply: config/progress/initialized/stuck/cachedValid/worldContext/animScale plus extensions remain unchanged.',
    'Selected block is required null OR an identity-preserved Dictionary with CURRENT rotate and lockRotation booleans. Nonnull properties alias canonical block_plan_rotation.rotate and block_plan_rotation.lock_rotation; no defaults, coercions, replacement object or general generated Block object model are introduced.',
    'Reuse SourceBlockPlanState.plan_rotation_state (N1360 facade) only when block is nonnull. Null retains the prior receiver rotation and reads no selected Block properties. The existing Block formula is not copied/re-registered.',
    'Returns the exact existing receiver via plan transport; no new plan allocation or reset. Actual Godot proof on Linux OR Windows suffices, no duplicate OS debt.',
]


def definitions():
    def a(typ, expr, rule, **extra):
        return backed(typ, SOURCE, expr, rule, **extra)

    projection = {
        'rotate': dict(type='bool', status='source-backed', alias_of='block_plan_rotation.rotate', java_source=BLOCK, java_expr='public boolean rotate;', java_method='Block.planRotation(int rot)', rule='Selected nonnull Block current rotate field, aliased to existing N1360 canonical input; no default inferred.'),
        'lockRotation': dict(type='bool', status='source-backed', alias_of='block_plan_rotation.lock_rotation', java_source=BLOCK, java_expr='public boolean lockRotation = true;', java_method='Block.planRotation(int rot)', rule='Selected nonnull Block current lockRotation field, aliased to existing N1360 canonical input; the initializer is not applied as a helper default.'),
    }
    inputs = {
        'frame': a('Dictionary', 'public BuildPlan set(int x, int y, int rotation, Block block){', 'Full existing twelve-field receiver plus preserved extensions; reuse canonical field names/types only. N3000 copy initialization/default rules do not apply; no reconstruction.', schema='source_build_plan_frame'),
        'x': a('int', 'this.x = x;', 'Required source x parameter assigned unchanged, including signed coordinates.'),
        'y': a('int', 'this.y = y;', 'Required source y parameter assigned unchanged, including signed coordinates.'),
        'rotation': a('int', 'if(block != null) this.rotation = block.planRotation(rotation);', 'Required source rotation argument passed to existing N1360 only for nonnull block; null ignores it and preserves old receiver rotation. No modulo/clamp.'),
        'block': a('Variant', 'this.block = block;', 'Required nullable selected Block identity. null OR Dictionary carrying current rotate/lockRotation projection; nested schema applies only when nonnull. Same selected Dictionary assigned into frame.block without mutation.', schema='source_build_plan_set_block_projection'),
    }
    outputs = {
        'plan': a('Dictionary', 'return this;', 'Exact same existing twelve-field mutable receiver identity; five fields are updated conditionally and seven source fields/extensions preserved. N3000 copy defaults are not reapplied.', schema='source_build_plan_frame'),
    }
    return projection, inputs, outputs


def verify():
    evidence = [(SOURCE, expr) for expr in EXACT_EXPRS]
    for keys in definitions():
        evidence.extend((meta['java_source'], meta['java_expr']) for meta in keys.values())
    evidence.append((BLOCK, 'public int planRotation(int rot){'))
    missing = [(source, expr) for source, expr in evidence if expr not in (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8')]
    for source, expr in missing:
        print('MISSING: %s: %s' % (source, expr))
    print('%d/%d exprs present' % (len(evidence) - len(missing), len(evidence)))
    return int(bool(missing))


def main():
    assert SLICE.startswith('N') and SLICE[1:].isdigit(), 'Parent must allocate/replace draft placeholder before registration'
    assert verify() == 0, 'Upstream evidence changed; do not register'
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    if SLICE in ledger:
        assert ledger[SLICE]['java_method'] == JAVA_METHOD and ledger[SLICE]['godot_owner'] == OWNER, 'Allocated N belongs to another slice'
    projection, inputs, outputs = definitions()
    symbols = {}
    names = []
    for name, keys in [('source_build_plan_set_block_projection', projection), (PREFIX + '_input', inputs), (PREFIX + '_result', outputs)]:
        for field, meta in keys.items():
            meta['used_by'] = [OWNER]
            symbol = name + '.' + field
            names.append(symbol)
            entry = dict(status=meta['status'], godot_owner=OWNER, godot_symbol=symbol, java_source=meta['java_source'], java_method=meta.get('java_method', JAVA_METHOD), java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            if 'alias_of' in meta:
                entry['alias_of'] = meta['alias_of']
            symbols[symbol] = entry
        source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=OWNER, source_slice=SLICE, keys=keys, runtime_proof=PROOF, rule='BuildPlan.set boundary reusing full existing frame and exact selected nullable Block projection; no new planRotation owner.'))
    # Do NOT upsert source_build_plan_frame or N3000/N1360 metadata.
    source_symbols.upsert_source_api_contract(GODOT, OWNER, dict(status='active', source_slice=SLICE, java_source=SOURCE, source_method=JAVA_METHOD, params=[dict(name=k, type=v['type'], schema=PREFIX + '_input.' + k) for k, v in inputs.items()], return_type='Dictionary', return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Full existing BuildPlan receiver, required nullable selected Block Dictionary; call existing N1360 on nonnull only, return exact same receiver as plan envelope. Generated/live integration deferred.'))
    source_symbols.upsert_source_slice(GODOT, SLICE, dict(status='done', java_source=SOURCE, java_class='mindustry.entities.units.BuildPlan', java_method=JAVA_METHOD, godot_owner=OWNER, exact_exprs=EXACT_EXPRS, source_symbols=names, tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))
    source_symbols.upsert_source_symbols(GODOT, symbols)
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
    for name, module in modules.items():
        if module.get('canonical_module') == 'api_contracts':
            selected = source_ssot.build_extension_shard(GODOT, name)[module['root_key']]
            if OWNER in selected:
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
