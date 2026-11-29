"""Register Rules.TeamRules.write(Json) (N2545).

Rules.TeamRules.write(Json) (Rules.java:397-403, inner class
TeamRules at Rules.java:388) is one slice (batch C8-7
slot A): a sparse write -- it iterates Team.all (team id
ascending) and writes only the non-null TeamRule entries,
keyed by team id as a string (`team.id + ""`), via
json.writeValue(team.id + "", values[team.id],
TeamRule.class).

The GD model is a pure state transform on the sparse frame
teams dict (the N2098/N2505 open-dict model: a key absent
from the frame IS a null entry in the Java values array):
the output is the one-key envelope {"write": {str(team_id):
rule_dict}} with only non-null entries, keys in ascending
team-id order. The arc serializer json.writeValue is NOT
ported -- the rule dicts arrive pre-serialized in the frame
and pass through verbatim (duplicated, never aliased). The
slice never iterates a fixed 0..255 range: only keys
present in the frame are emitted (Team.all has 256 slots,
Team.java:28, but the frame is sparse by design).

Two body lines are generic, not twins (draft C8-7 §1):
the loop header `for(Team team : Team.all){` is an
exact_expr of N1356 (Block.load) -- a shared loop header,
like `super.write(write);` with 13 owners -- and the bare
declaration `public void write(Json json){` is an
exact_expr of N1783 (Attributes.write) -- a shared override
signature, per the N2481/N2503 precedent. N2505
(Rules.copy) reserved this slice in its deferred_exprs:
"TeamRules is a custom JsonSerializable: its write emits
only non-null entries keyed by team id ... a sparse
'teams' dict in the input frame is copied as-is".

One GD function on the existing file
SourceRulesRuntimeState.gd (home of the earlier Rules
slices), placed AFTER source_game_rules_state (N2098) and
BEFORE source_team_cheating_state (N2099), because the
TeamRules class (Rules.java:388) comes after every Rules
accessor in Rules.java (copy 244 / mode 248 / the 263-317
group). One slice source: Rules.java.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
RULES = 'core/src/mindustry/game/Rules.java'
PROOF = '/root/C07TeamRulesWriteProof'
WRITE_OWNER = 'SourceRulesRuntimeState.source_team_rules_write_state'
TESTS = ['test_c07_team_rules_write_registration', 'test_all_c07_team_rules_write_input_evidence_is_exact', 'test_team_rules_write_state', 'test_reference_graph_and_actual_c07_team_rules_write']
# The slice source the N2545 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/game/Rules.java',
]
EXACT_EXPRS = [
    '        @Override',
    '        public void write(Json json){',
    '            for(Team team : Team.all){',
    '                if(values[team.id] != null){',
    '                    json.writeValue(team.id + "", values[team.id], TeamRule.class);',
    '                }',
    '            }',
    '        }',
]
JAVA_METHOD = 'TeamRules.write(Json)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'TeamRule has 24 fields and no transient field (Rules.java:324-372; C8-7 draft §3 recount -- not 26 as the C8-6 draft §2.1 said), so arc Json writes every field of a rule dict; the rule dicts arrive pre-serialized in the input frame and write() passes them through verbatim (duplicated, never aliased) -- no field is re-derived or dropped here.',
    'Sparse frame model (the N2098/N2505 open-dict model): only keys present in the input teams dict are emitted; a key absent from the frame IS a null entry in the Java values array and is omitted from the output -- write() never iterates a fixed 0..255 range over Team.all (Team.java:28), even though Team.all has 256 slots.',
    'Key order follows Team.all (team id ascending); GD Dictionaries preserve insertion order, so the output keys are emitted sorted numerically ascending, and the test pins that order. Frame keys may be ints (built in GDScript) or strings (from JSON) -- output keys are always strings (`team.id + ""`); a non-numeric key has no Java counterpart and is outside this slice\'s contract.',
    'The arc serializer json.writeValue is NOT ported -- there is no Json object in GD; the rule dicts arrive pre-serialized in the frame. The matching read half is TeamRules.read (Rules.java:406-410, batch C8-7 slot B), which overlays a data dict onto the same sparse frame.',
    'Rules.TeamRules.write(Json) Windows Godot proof -- debt in GOAL.md section 5: the N2545 proof runs headless on Linux here and waits for a Windows Godot run.',
]


def definitions():
    def a(typ, expr, rule, source=RULES, **extra):
        return backed(typ, source, expr, rule, **extra)

    write_inputs = {
        'teams': a('Dictionary', '        final TeamRule[] values = new TeamRule[Team.all.length];', 'The sparse TeamRules frame (Rules.java:389, `final TeamRule[] values = new TeamRule[Team.all.length];` -- the N2098/N2505 open-dict model): a Dictionary {team_id: rule_dict | null} where a missing key IS a null entry in the Java values array; keys may be ints (built in GDScript) or strings (from JSON). GD emits only the non-null entries, keyed by team id as a string, in ascending team-id order.'),
    }
    write_outputs = {
        'write': a('Dictionary', '                    json.writeValue(team.id + "", values[team.id], TeamRule.class);', 'The written TeamRules (Rules.java:400, `json.writeValue(team.id + "", values[team.id], TeamRule.class);`): a Dictionary {str(team_id): rule_dict} with only the non-null entries, keys in ascending team-id order, each rule dict deep-duplicated so the output never aliases the input frame -- returned in the one-key envelope {"write": ...}.'),
    }
    return write_inputs, write_outputs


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
    write_inputs, write_outputs = definitions()

    entries = [
        ('N2545', WRITE_OWNER, 'source_team_rules_write_state', RULES, 'mindustry.game.Rules', JAVA_METHOD, write_inputs, write_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Rules.TeamRules.write(Json) state from Rules.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Rules.TeamRules.write(Json) state from Rules.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2545'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2545', dict(status='done', java_source=RULES, java_class='mindustry.game.Rules', java_method=JAVA_METHOD, godot_owner=WRITE_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2545'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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
