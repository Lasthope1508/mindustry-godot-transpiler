"""Register Rules.TeamRules.get(Team) (N2547).

Rules.TeamRules.get(Team) (Rules.java:391-394, inner class
TeamRules at Rules.java:388) is one slice (batch C8-7
slot C): a lazy get-or-create MUTATOR -- TeamRule out =
values[team.id]; return out == null ? (values[team.id] =
new TeamRule(team)) : out. An existing entry is returned
unchanged and the frame is left alone; an absent entry is
created from the 24-field no-arg-ctor defaults
(Rules.java:324-372), with the derelict branch of
TeamRule(Team) (Rules.java:376-381,
protectCores/checkPlacement = false for Team.derelict)
applied only here, then written into teams[team.id] and
returned.

The GD model takes the sparse teams frame (the N2098/N2505
open-dict model: a key absent from the frame IS a null
entry in the Java values array) plus team_id and
team_is_derelict, and returns the two-key envelope
{"rule": ..., "teams": ...} -- the updated frame. The
returned rule is the SAME object stored in the frame (Java
reference semantics: values[team.id] is assigned the new
TeamRule and that same reference is returned), so mutating
the returned rule mutates the frame entry.

TWIN-REGISTER (main thread approved 2026-11-30, the N2474
shape): the return line `return out == null ?
(values[team.id] = new TeamRule(team)) : out;` IS an
exact_expr of N2099 (TeamComp.cheating(), which quoted
the whole `state.rules.teams.get(this)` call chain plus
the get() body as dependency evidence) and N2107
(PowerGraph.update, which quoted the same return line).
Neither ported get() as a GD function -- this slice is
the owner of source_team_rules_get_state; N2099/N2107
remain evidence-only owners. The first body line
`TeamRule out = values[team.id];` is 0-hit in the
ledger.

Two traps, both pinned by the proof (draft C8-7 §3):
(a) the 24-field defaults come from the NO-ARG ctor
TeamRule() field initializers (Rules.java:324-372,
recounted in draft C8-7 §3 -- not 26 as the C8-6 draft
§2.1 said); the derelict branch (protectCores/
checkPlacement = false) is applied ONLY on creation
here -- never for an existing entry, and never on read
(N2546 uses the no-arg ctor, so a derelict team read
in keeps protectCores/checkPlacement = true). (b) the
frame is sparse -- an absent key IS null in the Java
values array; a string-keyed twin of an int id is the
same team, so get looks the int key up first, then the
string key, and returns the existing rule unchanged.

One GD function on the existing file
SourceRulesRuntimeState.gd (home of the earlier Rules
slices), placed BEFORE source_team_rules_write_state
(N2545) and source_team_rules_read_state (N2546),
because inside the TeamRules class (Rules.java:388) get
(391) precedes write (397) and read (406) in Java
order. One slice source: Rules.java.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
RULES = 'core/src/mindustry/game/Rules.java'
PROOF = '/root/C07TeamRulesGetProof'
GET_OWNER = 'SourceRulesRuntimeState.source_team_rules_get_state'
TESTS = ['test_c07_team_rules_get_registration', 'test_all_c07_team_rules_get_input_evidence_is_exact', 'test_team_rules_get_state', 'test_reference_graph_and_actual_c07_team_rules_get']
# The slice source the N2547 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/game/Rules.java',
]
EXACT_EXPRS = [
    '        public TeamRule get(Team team){',
    '            TeamRule out = values[team.id];',
    '            return out == null ? (values[team.id] = new TeamRule(team)) : out;',
    '        }',
]
JAVA_METHOD = 'TeamRules.get(Team)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Twin-register (main thread approved 2026-11-30, the N2474 shape): the return line `return out == null ? (values[team.id] = new TeamRule(team)) : out;` is an exact_expr of N2099 (TeamComp.cheating(), which quoted the whole `state.rules.teams.get(this)` call chain plus the get() body as dependency evidence) and N2107 (PowerGraph.update, which quoted the same return line). Neither ported get() as a GD function -- N2547 is the owner of source_team_rules_get_state; N2099/N2107 remain evidence-only owners. The first body line `TeamRule out = values[team.id];` is 0-hit in the ledger.',
    '24-field defaults and the derelict branch (Rules.java:324-372 and 376-381): a created rule carries the no-arg-ctor defaults -- aiCoreSpawn/protectCores/checkPlacement = true, cheat/fillItems/infiniteResources/prebuildAi/buildAi/rtsAi = false, buildAiTier = 1f, rtsMinSquad = 4, rtsMaxSquad = 50, rtsMinWeight = 1.2f, unitFactoryActivationDelay = 0f, all seven unit/block multipliers = 1f, extraCoreBuildRadius = 0f. The derelict branch of TeamRule(Team) (protectCores/checkPlacement = false for Team.derelict) applies ONLY when creating a rule for a derelict team here -- never for an existing entry, and never on read (N2546 uses the no-arg ctor, so a derelict team read in keeps protectCores/checkPlacement = true).',
    'Lazy get-or-create, same-object return (Rules.java:391-394): an existing entry is returned unchanged and the frame is left alone; an absent entry is created fresh, written into teams[team_id], and returned -- the returned rule IS the object stored in the frame (Java reference semantics: values[team.id] is assigned the new TeamRule and that same reference is returned), so mutating the returned rule mutates the frame entry. A second get for the same team returns the stored rule, never a fresh one.',
    'Sparse frame and key forms: the frame is a sparse dict (the N2098/N2505 open-dict model) -- an absent key IS a null entry in the Java values array, and an explicit null entry is also null, so both trigger creation. Frame keys may be ints (built in GDScript) or strings (from JSON); get looks the int key up first, then the string key, and returns an existing string-keyed rule unchanged. A created rule is always stored under the int key.',
    'Rules.TeamRules.get(Team) Windows Godot proof -- debt in GOAL.md section 5: the N2547 proof runs headless on Linux here and waits for a Windows Godot run.',
]


def definitions():
    def a(typ, expr, rule, source=RULES, **extra):
        return backed(typ, source, expr, rule, **extra)

    get_inputs = {
        'teams': a('Dictionary', '        final TeamRule[] values = new TeamRule[Team.all.length];', 'The existing sparse TeamRules frame (Rules.java:389, `final TeamRule[] values = new TeamRule[Team.all.length];` -- the N2098/N2505 open-dict model): a Dictionary {team_id: rule_dict | null} where a missing key IS a null entry in the Java values array; keys may be ints (built in GDScript) or strings (from JSON). Get returns the stored rule for the team, or creates one, writes it into teams[team_id], and returns it -- the frame is mutated in place on creation only.'),
        'team_id': a('int', '            TeamRule out = values[team.id];', 'The team to get the rule for (Rules.java:392, `TeamRule out = values[team.id];`): the int index into the Java values array; the frame is keyed by the same id (int first, then the string form on lookup).'),
        'team_is_derelict': a('bool', '            if(team == Team.derelict){', 'Whether the team is Team.derelict (Rules.java:379, `if(team == Team.derelict){` in the TeamRule(Team) ctor): only when creating a rule for a derelict team are protectCores/checkPlacement set to false; for an existing entry the flag is ignored, and for a non-derelict creation the no-arg-ctor defaults stand.'),
    }
    get_outputs = {
        'rule': a('Dictionary', '            return out == null ? (values[team.id] = new TeamRule(team)) : out;', 'The TeamRule for the team (Rules.java:393, `return out == null ? (values[team.id] = new TeamRule(team)) : out;`): the existing rule unchanged, or the freshly created rule with the 24-field defaults and the derelict branch applied when team_is_derelict -- the SAME object stored in teams[team_id].'),
        'teams': a('Dictionary', '            return out == null ? (values[team.id] = new TeamRule(team)) : out;', 'The TeamRules frame after the get (Rules.java:393, `return out == null ? (values[team.id] = new TeamRule(team)) : out;`): unchanged when the entry existed, otherwise the same frame object with the created rule written into teams[team_id] -- returned in the two-key envelope {"rule": ..., "teams": ...}.'),
    }
    return get_inputs, get_outputs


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
    get_inputs, get_outputs = definitions()

    entries = [
        ('N2547', GET_OWNER, 'source_team_rules_get_state', RULES, 'mindustry.game.Rules', JAVA_METHOD, get_inputs, get_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Rules.TeamRules.get(Team) state from Rules.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Rules.TeamRules.get(Team) state from Rules.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2547'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2547', dict(status='done', java_source=RULES, java_class='mindustry.game.Rules', java_method=JAVA_METHOD, godot_owner=GET_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2547'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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
