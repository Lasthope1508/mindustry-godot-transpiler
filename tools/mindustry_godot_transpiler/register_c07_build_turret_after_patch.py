"""Register BuildTurret.afterPatch() (N2500).

BuildTurret.afterPatch() (BuildTurret.java:72-78) is one
slice (batch C8 slot 3):
    @Override
    public void afterPatch(){
        super.afterPatch();
        unitType.rotateSpeed = rotateSpeed;
        unitType.buildBeamOffset = buildBeamOffset;
        unitType.buildRange = range;
        unitType.buildSpeed = buildSpeed;
    }
on `public class BuildTurret extends BaseTurret{`
(BuildTurret.java:27) -- a BLOCK method (Java :72),
standing BEFORE the inner class BuildTurretBuild
(Java :92), so the GD function sits at the head of
SourceBuildTurretBuildState.gd, before every
BuildTurretBuild function (first: canControl, :103-105,
N2480). GD models the mutator as a state transform: the
four live block fields + the current unit-type state
(the init() product, N2426) + the precomputed
super.afterPatch() result go in, the synced unit-type
state comes out; the caller's dict is not mutated.
TRAP: `unitType` is `public @Nullable UnitType
unitType;` (BuildTurret.java:37) and the body has NO
null-guard -- in the real lifecycle init()
(BuildTurret.java:50-58) assigns it before afterPatch
runs, so GD takes unitType as a REQUIRED input and
invents no fallback or null branch. TRAP: the 4
assignments OVERWRITE the values the anonymous UnitType
init block just set (BuildTurret.java:63-66,
`rotateSpeed = BuildTurret.this.rotateSpeed;` ...) --
afterPatch is a sync point, so the result carries the
live BLOCK field values, not the stale unit-type
values; every other unit-type field (hidden, internal,
speed, hitSize, health, itemCapacity, constructor --
the N2426 init constants) survives untouched. TRAP:
`range` is the Block field `range`, assigned straight
to unitType.buildRange -- no formula, no turret-range
recompute (the GD param is `range_value`, the
source_turret_range_state precedent). TRAP:
`buildSpeed` is the BuildTurret BLOCK field
(BuildTurret.java:33, `public float buildSpeed = 1f;`,
build-tower def 1.5f at Blocks.java:2003) -- NOT
Rules.buildSpeed(Team) (N2472) and NOT
Rules.unitBuildSpeed (N2464). The super leg is
Block.afterPatch, already ported at N1703 (owner
PortGame.source_block_after_patch_stats_bars_state):
its result arrives as the precomputed `super_after_patch`
input frame and is passed through unchanged -- NOT
re-ported here. One slice source: BuildTurret.java.

TWIN-REGISTER -- approved explicitly by the main thread
for N2500 (2026-11-28 ~22:11). The body literals are
ALREADY exact_exprs of N2184 (BuildTurretBuild.updateTile,
owner GD SourceBuildTurretBuildState.
source_build_turret_power_status_row_state, whose
comment lists all 136 class-context exprs including
`public void afterPatch(){`, `super.afterPatch();` and
the 4 unitType assignments): N2184 cites the
BuildTurret.java:72-78 rows only as class-context /
dependency evidence for its power-status rows -- N2184
ports NO afterPatch function (its godot_owner is the
power-status row state), and its own deferred_exprs
reserve the sibling Block method setStats "waits for
its own slice". The decl + `super.afterPatch();` are
also exact_exprs of N1703 (Block.afterPatch), which
ports the SUPER method, not this override. java_method
`BuildTurret.afterPatch()` is 0-hit, registry
`build_turret_after_patch` is 0-hit, and no GD function
computes it yet, so this slice adds a real new GD
function -- NOT a duplicate like TeamData.active(),
which was permanently excluded because its behaviour
was already ported by N2074/N2075. Precedent for twin
registration with explicit main-thread approval: N2482
(warmup, same owner N2184, same BuildTurret.java
cluster), N2474 (isCampaign, literal owned by N2124),
N2477/N2480 (buildRotation/canControl, literals owned
by N2184), N2421, N2389, N2418. N2184 is the original
owner of the literals. One slice source: BuildTurret.java.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
BUILD_TURRET = 'core/src/mindustry/world/blocks/defense/BuildTurret.java'
PROOF = '/root/C07BuildTurretAfterPatchProof'
AFTER_PATCH_OWNER = 'SourceBuildTurretBuildState.source_build_turret_after_patch_state'
TESTS = ['test_c07_build_turret_after_patch_registration', 'test_all_c07_build_turret_after_patch_input_evidence_is_exact', 'test_build_turret_after_patch_state', 'test_reference_graph_and_actual_c07_build_turret_after_patch']
# The 1 slice source the N2500 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in this file.
SLICE_SOURCES = [
    'core/src/mindustry/world/blocks/defense/BuildTurret.java',
]
EXACT_EXPRS = [
    '    public void afterPatch(){',
    '        super.afterPatch();',
    '        unitType.rotateSpeed = rotateSpeed;',
    '        unitType.buildBeamOffset = buildBeamOffset;',
    '        unitType.buildRange = range;',
    '        unitType.buildSpeed = buildSpeed;',
    '    public @Nullable UnitType unitType;',
]
JAVA_METHOD = 'BuildTurret.afterPatch()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'BuildTurret.afterPatch() is a TWIN-REGISTER with explicit main-thread approval (2026-11-28 ~22:11): the literals `public void afterPatch(){`, `super.afterPatch();`, `unitType.rotateSpeed = rotateSpeed;`, `unitType.buildBeamOffset = buildBeamOffset;`, `unitType.buildRange = range;` and `unitType.buildSpeed = buildSpeed;` are also exact_exprs of N2184 (BuildTurretBuild.updateTile), which cites the BuildTurret.java:72-78 rows only as class-context evidence and ports no afterPatch function; N2184 is the original owner of the literals. The decl + super call are also exact_exprs of N1703 (Block.afterPatch, the super method). Precedent: N2482 (warmup, same owner), N2474, N2477, N2480, N2421, N2389, N2418.',
    'Block.afterPatch() itself (N1703, PortGame.source_block_after_patch_stats_bars_state -- barMap.clear, setBars, offset/sizeOffset, itemFilter/liquidFilter, consumeBuilder apply) is NOT re-ported in this slice: the super.afterPatch() result arrives as the precomputed `super_after_patch` input frame and is passed through unchanged.',
    'The `unitType == null` case is NOT modeled: `unitType` is @Nullable (BuildTurret.java:37) but afterPatch has no null-guard (Java would NPE); in the real lifecycle init() (BuildTurret.java:50-58) assigns unitType before afterPatch runs, so GD takes the unit-type state as a required input -- do not invent a fallback or null branch.',
    'BuildTurret.setStats() (BuildTurret.java:81-85, `stats.addPercent(Stat.buildSpeed, buildSpeed);`) is NOT in this slice: it is the next Block method in Java order, a twin-register with N2184 approved at the same time (2026-11-28 ~22:11), and waits for its own slice (backup A of the C8 batch 4).',
    'BuildTurret.afterPatch() Windows Godot proof -- debt in GOAL.md section 5: the N2500 proof runs headless on Linux here and waits for a Windows Godot run.',
]


def definitions():
    def a(typ, expr, rule, source=BUILD_TURRET, **extra):
        return backed(typ, source, expr, rule, **extra)

    after_patch_inputs = {
        'rotate_speed': a('float', '        unitType.rotateSpeed = rotateSpeed;', 'The live block field `rotateSpeed` (BaseTurret.java:23, default 5f; the BuildTurret constructor sets 10f, BuildTurret.java:45) read at BuildTurret.java:74: afterPatch assigns it straight onto unitType.rotateSpeed, overwriting the value the anonymous UnitType init block set at BuildTurret.java:63.'),
        'build_beam_offset': a('float', '        unitType.buildBeamOffset = buildBeamOffset;', 'The live block field `public float buildBeamOffset = 5f;` (BuildTurret.java:34) read at BuildTurret.java:75: assigned straight onto unitType.buildBeamOffset, overwriting the init value of BuildTurret.java:64.'),
        'range_value': a('float', '        unitType.buildRange = range;', 'The live BLOCK field `range` read at BuildTurret.java:76: assigned straight onto unitType.buildRange -- no formula, no turret-range recompute (the GD name is `range_value`, the source_turret_range_state precedent; the build-tower def sets range = 200f, Blocks.java:2001).'),
        'build_speed': a('float', '        unitType.buildSpeed = buildSpeed;', 'The live BuildTurret BLOCK field `public float buildSpeed = 1f;` (BuildTurret.java:33; build-tower def 1.5f, Blocks.java:2003) read at BuildTurret.java:77: assigned straight onto unitType.buildSpeed -- NOT Rules.buildSpeed(Team) (N2472) and NOT Rules.unitBuildSpeed (N2464).'),
        'unit_type': a('Dictionary', '    public @Nullable UnitType unitType;', 'The current builder unit-type state (BuildTurret.java:37, `public @Nullable UnitType unitType;`): the Dictionary produced by init() (BuildTurret.java:56-67, ported at N2426 -- hidden, internal, speed, hit_size, health, item_capacity and the four synced fields). A REQUIRED input: afterPatch has no null-guard, and init() assigns unitType before afterPatch runs in the real lifecycle -- no fallback is invented. Only the four synced keys are overwritten; every other key survives untouched.'),
        'super_after_patch': a('Dictionary', '        super.afterPatch();', 'The precomputed result of super.afterPatch() (BuildTurret.java:73) = Block.afterPatch, already ported at N1703 (PortGame.source_block_after_patch_stats_bars_state): passed through unchanged as the frame half of the result -- NOT re-ported in this slice.'),
    }
    after_patch_outputs = {
        'unit_type': a('Dictionary', '        unitType.buildSpeed = buildSpeed;', 'The unit-type state after afterPatch (BuildTurret.java:72-78): a copy of the input unit_type with exactly the four synced keys overwritten from the live block fields (rotate_speed, build_beam_offset, build_range, build_speed -- the last assignment, BuildTurret.java:77, completes the sync); every other key (hidden, internal, speed, hit_size, health, item_capacity) survives untouched, and the caller\'s input Dictionary is not mutated.'),
    }
    return after_patch_inputs, after_patch_outputs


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
    after_patch_inputs, after_patch_outputs = definitions()

    entries = [
        ('N2500', AFTER_PATCH_OWNER, 'source_build_turret_after_patch_state', BUILD_TURRET, 'mindustry.world.blocks.defense.BuildTurret', JAVA_METHOD, after_patch_inputs, after_patch_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed BuildTurret.afterPatch() state from BuildTurret.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed BuildTurret.afterPatch() state from BuildTurret.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2500'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2500', dict(status='done', java_source=BUILD_TURRET, java_class='mindustry.world.blocks.defense.BuildTurret', java_method=JAVA_METHOD, godot_owner=AFTER_PATCH_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2500'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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
