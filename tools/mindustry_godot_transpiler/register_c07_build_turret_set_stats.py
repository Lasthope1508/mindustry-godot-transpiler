"""Register BuildTurret.setStats() (N2501).

BuildTurret.setStats() (BuildTurret.java:81-85) is one
slice (batch C8 slot 1):
    @Override
    public void setStats(){
        super.setStats();

        stats.addPercent(Stat.buildSpeed, buildSpeed);
    }
on `public class BuildTurret extends BaseTurret{`
(BuildTurret.java:27) -- a BLOCK method (Java :81),
standing after afterPatch (:72-78, N2500) and before
the inner class BuildTurretBuild (Java :92), so the GD
function sits between source_build_turret_after_patch_state
and source_build_turret_can_control_state in
SourceBuildTurretBuildState.gd. GD models the
stat-display as a pure function: the frame (canonical
first param, carrying no live keys for this block-level
stat read -- the N2309/N2224 per-def-param precedent)
+ the live block field buildSpeed go in, the one
addPercent row comes out. TRAP: `super.setStats();`
is Block.setStats, already ported at N1696 (owner
PortGame.source_block_set_stats_state): its rows are
NOT re-ported here -- this slice adds ONLY the one
`stats.addPercent(Stat.buildSpeed, buildSpeed);` row.
TRAP: `buildSpeed` is the BuildTurret BLOCK field
(BuildTurret.java:33, `public float buildSpeed = 1f;`,
build-tower def 1.5f at Blocks.java:2003) -- NOT
Rules.buildSpeed(Team) (N2472) and NOT
Rules.unitBuildSpeed (N2464). TRAP: setStats is
stat-display, NOT tick state -- there is NO driver
tick line (the N2309/N2224 setStats lifecycle
precedent). TRAP: Stats.addPercent renders
`(int)(value * 100)` with StatUnit.percent
(Stats.java:37-39, `add(stat, StatValues.number(
(int)(value * 100), StatUnit.percent));`) -- the row
stores the RAW build_speed; the percent conversion
happens at display time, not in this slice. One slice
source: BuildTurret.java.

TWIN-REGISTER -- approved explicitly by the main thread
for N2501 (2026-11-28 ~22:11, same approval as N2500).
The body literal `stats.addPercent(Stat.buildSpeed,
buildSpeed);` is ALREADY an exact_expr of N2184
(BuildTurretBuild.updateTile, owner GD
SourceBuildTurretBuildState.
source_build_turret_power_status_row_state, whose
comment lists all 136 class-context exprs including
the BuildTurret.java:81-85 rows): N2184 cites those
rows only as class-context / dependency evidence for
its power-status rows -- N2184 ports NO setStats
function (its godot_owner is the power-status row
state), and its own deferred_exprs reserve setStats
"waits for its own slice". The decl +
`super.setStats();` are generic (shared override
signature, the N2481 precedent) -- the super method
itself is Block.setStats, ported at N1696.
java_method `BuildTurret.setStats()` is 0-hit,
registry `build_turret_set_stats` is 0-hit, and no GD
function computes it yet, so this slice adds a real
new GD function -- NOT a duplicate like
TeamData.active(), which was permanently excluded
because its behaviour was already ported by
N2074/N2075. Precedent for twin registration with
explicit main-thread approval: N2482 (warmup, same
owner N2184, same BuildTurret.java cluster), N2500
(afterPatch, same owner), N2474 (isCampaign, literal
owned by N2124), N2477/N2480 (buildRotation/
canControl, literals owned by N2184), N2421, N2389,
N2418. N2184 is the original owner of the literal.
One slice source: BuildTurret.java.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
BUILD_TURRET = 'core/src/mindustry/world/blocks/defense/BuildTurret.java'
PROOF = '/root/C07BuildTurretSetStatsProof'
SET_STATS_OWNER = 'SourceBuildTurretBuildState.source_build_turret_set_stats_state'
TESTS = ['test_c07_build_turret_set_stats_registration', 'test_all_c07_build_turret_set_stats_input_evidence_is_exact', 'test_build_turret_set_stats_state', 'test_reference_graph_and_actual_c07_build_turret_set_stats']
# The 1 slice source the N2501 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in this file.
SLICE_SOURCES = [
    'core/src/mindustry/world/blocks/defense/BuildTurret.java',
]
EXACT_EXPRS = [
    '    public void setStats(){',
    '        super.setStats();',
    '        stats.addPercent(Stat.buildSpeed, buildSpeed);',
    '    public float buildSpeed = 1f;',
]
JAVA_METHOD = 'BuildTurret.setStats()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'BuildTurret.setStats() is a TWIN-REGISTER with explicit main-thread approval (2026-11-28 ~22:11): the literal `stats.addPercent(Stat.buildSpeed, buildSpeed);` is also an exact_expr of N2184 (BuildTurretBuild.updateTile), which cites the BuildTurret.java:81-85 rows only as class-context evidence and ports no setStats function; N2184 is the original owner of the literal. The decl + super call are generic (shared override signature, the N2481 precedent); the super method itself is Block.setStats, ported at N1696. Precedent: N2482 (warmup, same owner), N2500 (afterPatch, same owner), N2474, N2477, N2480, N2421, N2389, N2418.',
    'Block.setStats() itself (N1696, PortGame.source_block_set_stats_state) is NOT re-ported in this slice: the super.setStats() leg contributes its rows in its own slice; this slice adds ONLY the one `stats.addPercent(Stat.buildSpeed, buildSpeed);` row (BuildTurret.java:84).',
    'The addPercent display conversion is NOT modeled: Stats.addPercent renders `(int)(value * 100)` with StatUnit.percent (Stats.java:37-39, `add(stat, StatValues.number((int)(value * 100), StatUnit.percent));`) -- the row stores the RAW build_speed and the percent conversion happens at display time; the proof pins the raw value and the int(value * 100) display value, but no display renderer is ported here.',
    'There is NO driver tick line: setStats is a stat-display read, not a tick write (the N2309/N2224 setStats lifecycle precedent); the frame carries no live keys for this block-level stat read -- buildSpeed is per-def static state, not a live frame key (the N2212/N2224 per-def-param precedent), and the proof calls the pure function directly with per-def params.',
    'BuildTurret.setStats() Windows Godot proof -- debt in GOAL.md section 5: the N2501 proof runs headless on Linux here and waits for a Windows Godot run.',
]


def definitions():
    def a(typ, expr, rule, source=BUILD_TURRET, **extra):
        return backed(typ, source, expr, rule, **extra)

    set_stats_inputs = {
        'frame': a('Dictionary', '    public void setStats(){', 'The build-turret frame (BuildTurret.setStats, BuildTurret.java:81): carries no live keys for this block-level stat read -- buildSpeed is per-def static state, not a live frame key (the N2212 / N2224 per-def-param precedent); frame is the canonical first param of this family file.'),
        'build_speed': a('float', '    public float buildSpeed = 1f;', 'The live BuildTurret BLOCK field `public float buildSpeed = 1f;` (BuildTurret.java:33; build-tower def 1.5f, Blocks.java:2003) read at BuildTurret.java:84: passed straight to `stats.addPercent(Stat.buildSpeed, buildSpeed);` -- NOT Rules.buildSpeed(Team) (N2472) and NOT Rules.unitBuildSpeed (N2464).'),
    }
    set_stats_outputs = {
        'stat_row': a('Dictionary', '        stats.addPercent(Stat.buildSpeed, buildSpeed);', 'The Stat.buildSpeed row added by BuildTurret.setStats (BuildTurret.java:84, `stats.addPercent(Stat.buildSpeed, buildSpeed);`): {"stat": "Stat.buildSpeed", "kind": "percent", "value": build_speed} -- the row stores the RAW build_speed; Stats.addPercent renders (int)(value * 100) with StatUnit.percent at display time (Stats.java:37-39), so a build-tower def of 1.5f displays as 150%. Stat.buildSpeed is `buildSpeed = new Stat("buildSpeed"),` (Stat.java:30).'),
    }
    return set_stats_inputs, set_stats_outputs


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
    set_stats_inputs, set_stats_outputs = definitions()

    entries = [
        ('N2501', SET_STATS_OWNER, 'source_build_turret_set_stats_state', BUILD_TURRET, 'mindustry.world.blocks.defense.BuildTurret', JAVA_METHOD, set_stats_inputs, set_stats_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed BuildTurret.setStats() state from BuildTurret.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed BuildTurret.setStats() state from BuildTurret.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2501'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2501', dict(status='done', java_source=BUILD_TURRET, java_class='mindustry.world.blocks.defense.BuildTurret', java_method=JAVA_METHOD, godot_owner=SET_STATS_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2501'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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
