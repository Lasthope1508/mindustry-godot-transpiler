"""Register Rules.TeamRules.read(Json, JsonValue) (N2546).

Rules.TeamRules.read(Json, JsonValue) (Rules.java:406-410,
inner class TeamRules at Rules.java:388) is one slice
(batch C8-7 slot B): a conditional mutator (overlay, NO
clear first) -- for each JsonValue in jsonData it assigns
values[Integer.parseInt(value.name)] =
json.readValue(TeamRule.class, value), i.e. each data entry
OVERWRITES teams[int(key)] wholesale (no per-field merge);
keys absent from the data stay untouched.

The GD model overlays a data dict {str(team_id): rule_dict}
onto the existing sparse teams frame (the N2098/N2505
open-dict model: a key absent from the frame IS a null
entry in the Java values array) and returns the one-key
envelope {"read": teams} -- the same frame object, mutated
in place (the N2504 SpawnGroup.read precedent: read returns
{"read": group}, the input object mutated in place). Arc
json.readValue is NOT ported -- there is no Json object in
GD; the rule dicts arrive pre-parsed in the data dict.

Two traps, both pinned by the proof (draft C8-7 §2):
(a) arc readValue fills a missing field from the no-arg
ctor TeamRule() field initializers (Rules.java:324-372,
24 fields, recounted in draft C8-7 §3 -- not 26 as the
C8-6 draft §2.1 said), so a rule dict missing keys gets
the full defaults applied for the absent keys; provided
values always win over the defaults. (b) read uses the
NO-ARG ctor, NOT TeamRule(team) -- the derelict branch
(Rules.java:376-381, protectCores/checkPlacement = false
for Team.derelict) does NOT apply on read; only get()
(Rules.java:391-394, N2547) applies it. Key parse is
Integer.parseInt(value.name) -- GD int(key); output teams
keys are ints, and a pre-existing string-key twin of an
overlaid id is erased so one team id never has two frame
entries.

The bare declaration `public void read(Json json,
JsonValue jsonData){` is 0-hit in the ledger -- it is
NOT a twin (the N2481/N2503 shared-override-signature
precedent does not even apply here: the decl is simply
unowned). No slice deferred this read -- it is the other
half of the write/read pair with N2545 (Rules.TeamRules.
write), which khép the TeamRules serialization pair the
way N2503/N2504 did for SpawnGroup.

One GD function on the existing file
SourceRulesRuntimeState.gd (home of the earlier Rules
slices), placed AFTER source_team_rules_write_state
(N2545) and BEFORE source_team_cheating_state (N2099),
because inside the TeamRules class (Rules.java:388) read
(406) follows write (397) in Java order. One slice
source: Rules.java.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
RULES = 'core/src/mindustry/game/Rules.java'
PROOF = '/root/C07TeamRulesReadProof'
READ_OWNER = 'SourceRulesRuntimeState.source_team_rules_read_state'
TESTS = ['test_c07_team_rules_read_registration', 'test_all_c07_team_rules_read_input_evidence_is_exact', 'test_team_rules_read_state', 'test_reference_graph_and_actual_c07_team_rules_read']
# The slice source the N2546 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/game/Rules.java',
]
EXACT_EXPRS = [
    '        @Override',
    '        public void read(Json json, JsonValue jsonData){',
    '            for(JsonValue value : jsonData){',
    '                values[Integer.parseInt(value.name)] = json.readValue(TeamRule.class, value);',
    '            }',
    '        }',
]
JAVA_METHOD = 'TeamRules.read(Json, JsonValue)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'No-arg-ctor defaults (Rules.java:324-372, 24 fields): arc Json readValue fills a missing field from the no-arg ctor TeamRule() field initializers -- aiCoreSpawn/protectCores/checkPlacement = true, cheat/fillItems/infiniteResources/prebuildAi/buildAi/rtsAi = false, buildAiTier = 1f, rtsMinSquad = 4, rtsMaxSquad = 50, rtsMinWeight = 1.2f, unitFactoryActivationDelay = 0f, all seven unit/block multipliers = 1f, extraCoreBuildRadius = 0f. A rule dict missing keys gets exactly these defaults; provided values always win. The derelict branch of TeamRule(Team) (Rules.java:376-381, protectCores/checkPlacement = false) does NOT apply on read -- only get() (Rules.java:391-394, N2547) applies it.',
    'Overlay, no clear first (Rules.java:406-410): each data entry OVERWRITES teams[int(key)] wholesale -- no per-field merge, so old field values do NOT survive an overwrite (the gaps are filled by the no-arg-ctor defaults, entry 1); keys absent from the data stay untouched. A data entry whose rule is null assigns null (a cleared entry), the same as arc readValue returning null for a JSON null.',
    'Key parse and normalization: JsonValue.name is a string and Java parses it with Integer.parseInt(value.name) -- GD int(key) is the equivalent (no invented fallback; an unparseable key has no Java counterpart and is outside this slice\'s contract). Output teams keys are ints; a pre-existing string-key twin of an overlaid id is erased so one team id never has two frame entries. Frame keys may be ints (built in GDScript) or strings (from JSON) on input.',
    'The arc serializer json.readValue is NOT ported -- there is no Json object in GD; the rule dicts arrive pre-parsed in the data dict (content lookups already resolved upstream). The matching write half is TeamRules.write (Rules.java:397-403, N2545); together they close the TeamRules serialization pair the way N2503/N2504 did for SpawnGroup.',
    'Rules.TeamRules.read(Json, JsonValue) Windows Godot proof -- debt in GOAL.md section 5: the N2546 proof runs headless on Linux here and waits for a Windows Godot run.',
]


def definitions():
    def a(typ, expr, rule, source=RULES, **extra):
        return backed(typ, source, expr, rule, **extra)

    read_inputs = {
        'teams': a('Dictionary', '        final TeamRule[] values = new TeamRule[Team.all.length];', 'The existing sparse TeamRules frame (Rules.java:389, `final TeamRule[] values = new TeamRule[Team.all.length];` -- the N2098/N2505 open-dict model): a Dictionary {team_id: rule_dict | null} where a missing key IS a null entry in the Java values array; keys may be ints (built in GDScript) or strings (from JSON). Read overlays the data dict onto this frame (no clear first) and returns the same frame object, mutated in place.'),
        'data': a('Dictionary', '            for(JsonValue value : jsonData){', 'The read data (Rules.java:407, `for(JsonValue value : jsonData){`): a Dictionary {str(team_id): rule_dict} as emitted by TeamRules.write (N2545) -- each entry overwrites teams[int(key)] wholesale, with the 24-field no-arg-ctor defaults (Rules.java:324-372) filled in for missing keys; keys absent from the data leave the frame untouched.'),
    }
    read_outputs = {
        'read': a('Dictionary', '                values[Integer.parseInt(value.name)] = json.readValue(TeamRule.class, value);', 'The read TeamRules (Rules.java:408, `values[Integer.parseInt(value.name)] = json.readValue(TeamRule.class, value);`): the same teams frame object, mutated in place by the overlay -- returned in the one-key envelope {"read": ...}.'),
    }
    return read_inputs, read_outputs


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
    read_inputs, read_outputs = definitions()

    entries = [
        ('N2546', READ_OWNER, 'source_team_rules_read_state', RULES, 'mindustry.game.Rules', JAVA_METHOD, read_inputs, read_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Rules.TeamRules.read(Json, JsonValue) state from Rules.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Rules.TeamRules.read(Json, JsonValue) state from Rules.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2546'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2546', dict(status='done', java_source=RULES, java_class='mindustry.game.Rules', java_method=JAVA_METHOD, godot_owner=READ_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2546'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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
