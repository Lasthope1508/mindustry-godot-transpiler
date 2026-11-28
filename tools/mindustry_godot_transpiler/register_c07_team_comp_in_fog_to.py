"""Register TeamComp.inFogTo(Team) (N2495).

TeamComp.inFogTo(Team) (TeamComp.java:21-23) is one slice
(batch C8 slot 1):
    /** @return whether the center of this entity is visible to the viewing team. */
    boolean inFogTo(Team viewer){
        return this.team != viewer && !fogControl.isVisible(viewer, x, y);
    }
Package-private; the last TeamComp method -- when this
slice lands, TeamComp is fully ported (cheating N2099,
core N2491, closestCore N2489, closestEnemyCore N2490).
The callee FogControl.isVisible(Team, float, float)
(FogControl.java:113-115, `return isVisibleTile(team,
World.toTile(x), World.toTile(y));`, isVisibleTile
:117-124: fog off / team null / team.isAI() -> true,
no data -> false, else the discovered bit with a
clamp) is NOT ported, so its result arrives as the
precomputed is_visible input (the precomputed-input
precedent: N2477 buildRotation takes the precomputed
unit.rotation(), N2488 coloredName takes the
precomputed localized(), N2489 closestCore, N2490
closestEnemyCore and N2491 core take the precomputed
callee result). Short-circuit `&&`: team == viewer
returns false WITHOUT calling isVisible -- the GD
returns false before reading the input, so a null
(missing) is_visible is accepted in that branch; the
proof pins it (same-team + null still false). Teams
are compared by team_id (the N2099 cheating
precedent). The `x` / `y` / `team` of the call are
the entity's own fields (`@Import float x, y;`
TeamComp.java:13, `Team team = Team.derelict;` :15),
so they arrive as evidence inputs (team by id). One
GD function on the existing file
SourceRulesRuntimeState.gd (home of N2099
TeamComp.cheating, N2491 TeamComp.core, N2489
TeamComp.closestCore and N2490
TeamComp.closestEnemyCore), placed between
source_team_cheating_state and
source_team_comp_core_state because inFogTo()
(:21-23) comes before core() (:27-29) in
TeamComp.java. NOT a twin-register: the body literal
is a 0-hit in ledger exact_exprs (main-thread
verified). The declaration line `boolean inFogTo(Team
viewer){` also appears in 7 other inFogTo slices of
other classes (N592/N593/N594, N1096/N1097/N1098
with the bare java_method `inFogTo(Team viewer)`,
N1844 UnitComp.inFogTo whose body is `return
!fogControl.isVisible(viewer, x, y);` with no team
check) -- a generic signature collision only, the
bodies are different methods of different classes, so
no twin approval is needed. One slice source:
TeamComp.java.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
TEAM_COMP = 'core/src/mindustry/entities/comp/TeamComp.java'
PROOF = '/root/C07TeamCompInFogToProof'
IN_FOG_TO_OWNER = 'SourceRulesRuntimeState.source_team_comp_in_fog_to_state'
TESTS = ['test_c07_team_comp_in_fog_to_registration', 'test_all_c07_team_comp_in_fog_to_input_evidence_is_exact', 'test_team_comp_in_fog_to_state', 'test_reference_graph_and_actual_c07_team_comp_in_fog_to']
# The 1 slice source the N2495 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in this file.
SLICE_SOURCES = [
    'core/src/mindustry/entities/comp/TeamComp.java',
]
FORMULA = '        return this.team != viewer && !fogControl.isVisible(viewer, x, y);'
EXACT_EXPRS = [
    'abstract class TeamComp implements Posc{',
    '    @Import float x, y;',
    '    Team team = Team.derelict;',
    '    /** @return whether the center of this entity is visible to the viewing team. */',
    '    boolean inFogTo(Team viewer){',
    FORMULA,
]
JAVA_METHOD = 'TeamComp.inFogTo(Team)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'TeamComp.core() (TeamComp.java:27-29) is NOT in this slice: already ported as N2491 (source_team_comp_core_state, the sibling delegate right below this function) -- the two methods share the same file and the same x/y/team evidence, but each owns its own formula.',
    'TeamComp.closestCore() (TeamComp.java:31-34) is NOT in this slice: already ported as N2489 (source_team_comp_closest_core_state, the sibling delegate below core) -- the Geometry.findClosest scan lives in the N2392 callee and is never re-implemented here.',
    'TeamComp.closestEnemyCore() (TeamComp.java:36-39) is NOT in this slice: already ported as N2490 (source_team_comp_closest_enemy_core_state, the sibling delegate below closestCore) -- the enemy-core scan lives in the N2354 callee and is never re-implemented here.',
    'FogControl.isVisible(Team, float, float) (FogControl.java:113-115) is the callee, NOT ported: its result arrives as the precomputed is_visible input -- the isVisibleTile lookup (FogControl.java:117-124: fog off / team null / team.isAI() -> true, no data -> false, else the discovered bit with a clamp) lives in a later slice and is never re-implemented here; this slice only negates the precomputed value when the teams differ, and never consults it when team == viewer (short-circuit &&).',
    'TeamComp.inFogTo() Windows Godot proof -- debt in GOAL.md section 5: the N2495 proof runs headless on Linux here and waits for a Windows Godot run.',
]


def definitions():
    def a(typ, expr, rule, source=TEAM_COMP, **extra):
        return backed(typ, source, expr, rule, **extra)

    in_fog_to_inputs = {
        'x': a('float', '    @Import float x, y;', 'The query x (TeamComp.java:13, `    @Import float x, y;`): the entity position x -- evidence of the calling entity, the N2099 cheating precedent; inFogTo() itself takes no position, the fields pin which entity\'s team is queried.'),
        'y': a('float', '    @Import float x, y;', 'The query y (TeamComp.java:13, `    @Import float x, y;`): the entity position y -- evidence of the calling entity, the N2099 cheating precedent; inFogTo() itself takes no position, the fields pin which entity\'s team is queried.'),
        'team_id': a('int', '    Team team = Team.derelict;', 'The team id (TeamComp.java:15, `    Team team = Team.derelict;`, default derelict): the entity team compared against the viewer -- by id, the N2099 cheating precedent; evidence of the call.'),
        'viewer_team_id': a('int', '    boolean inFogTo(Team viewer){', 'The viewer team id (TeamComp.java:22, `    boolean inFogTo(Team viewer){`): the team the entity\'s center visibility is checked against -- by id, the N2099 cheating precedent; the short-circuit compares this against team_id.'),
        'is_visible': a('Variant', FORMULA, 'The precomputed callee result (TeamComp.java:23, `        return this.team != viewer && !fogControl.isVisible(viewer, x, y);`): whatever FogControl.isVisible(viewer, x, y) returns -- true when the entity center is visible to the viewer, false when hidden. The value arrives already computed (the fog lookup lives in a later slice); this slice only negates it when the teams differ. Null means no visibility value was supplied -- only legitimate in the short-circuit branch (team == viewer), where the GD returns false without reading it.'),
    }
    in_fog_to_outputs = {
        'in_fog_to': a('bool', FORMULA, 'Whether the entity center is in fog to the viewer (TeamComp.java:23): false when team_id == viewer_team_id (short-circuit &&, isVisible never consulted) or when the precomputed is_visible is true; true only when the teams differ and the precomputed is_visible is false.'),
    }
    return in_fog_to_inputs, in_fog_to_outputs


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
    in_fog_to_inputs, in_fog_to_outputs = definitions()

    entries = [
        ('N2495', IN_FOG_TO_OWNER, 'source_team_comp_in_fog_to_state', TEAM_COMP, 'mindustry.entities.comp.TeamComp', JAVA_METHOD, in_fog_to_inputs, in_fog_to_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed TeamComp.inFogTo() state from TeamComp.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed TeamComp.inFogTo() state from TeamComp.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2495'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2495', dict(status='done', java_source=TEAM_COMP, java_class='mindustry.entities.comp.TeamComp', java_method=JAVA_METHOD, godot_owner=IN_FOG_TO_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2495'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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
