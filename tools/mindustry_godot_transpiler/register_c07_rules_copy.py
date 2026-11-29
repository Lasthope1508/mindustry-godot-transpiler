"""Register Rules.copy() (N2505).

Rules.copy() (Rules.java:244-246) is one slice (batch C8-6
slot 2): a JSON round-trip deep copy -- `return
JsonIO.copy(this);` -- where JsonIO.copy(T) =
read(object.getClass(), write(object)) (JsonIO.java:75-77).
Frame B (main thread decided 2026-11-29): the copy is a
frame-agnostic deep duplicate of the open rules_state dict
(the N2098 open-dict model) -- `duplicate(true)`. No
canonical full-Rules frame exists in SSOT (Rules has 113
top-level fields, counted two independent ways in the C8-6
draft §2.1; each Rules slice uses its own minimal
rules_state shape), so no shape is invented here: every key
present is copied deeply, every key absent stays absent (in
the open-dict model "absent" IS the Java default, because
every consumer reads with `.get(key, java_default)`).

The round-trip drops no top-level Rules field (Rules
declares no transient field -- arc Json.java:174-175 skips
transient and static fields only) but drops transient
fields INSIDE nested objects (MapObjectives parents/
children/editorX/Y/depFinished/arrayIndex/fetchedText/
fetchedRegion) and changes the representation of content
refs (Sector -> "planet-id", Color -> hex string, Team ->
id, ItemStack -> {"item", "amount"}) -- both already hold
in the input frame, which arrives pre-serialized; copy
passes them through verbatim. TeamRules custom write emits
only non-null entries by team id, so a sparse "teams" dict
stays sparse. The result is the one-key envelope {"copy":
<deep duplicate>}; the input dict is never mutated
(duplicate(true) builds a fresh tree).

One GD function on the existing file
SourceRulesRuntimeState.gd (home of the earlier Rules
slices), placed BEFORE source_rules_mode_state because
copy() (Rules.java:244-246) comes before mode()
(Rules.java:248-261) in Rules.java. Two slice sources:
Rules.java (the method) and JsonIO.java (the JsonIO.copy
it delegates to). One slice source: Rules.java.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
RULES = 'core/src/mindustry/game/Rules.java'
JSON_IO = 'core/src/mindustry/io/JsonIO.java'
PROOF = '/root/C07RulesCopyProof'
COPY_OWNER = 'SourceRulesRuntimeState.source_rules_copy_state'
TESTS = ['test_c07_rules_copy_registration', 'test_all_c07_rules_copy_input_evidence_is_exact', 'test_rules_copy_state', 'test_reference_graph_and_actual_c07_rules_copy']
# The 2 slice sources the N2505 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/game/Rules.java',
    'core/src/mindustry/io/JsonIO.java',
]
EXACT_EXPRS = [
    '    /** Copies this ruleset exactly. Not efficient at all, do not use often. */',
    '    public Rules copy(){',
    '        return JsonIO.copy(this);',
    '    public static <T> T copy(T object){',
    '        return read((Class<T>)object.getClass(), write(object));',
]
JAVA_METHOD = 'Rules.copy()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Frame B (main thread decided 2026-11-29): copy() is a frame-agnostic deep duplicate of the open rules_state dict (the N2098 open-dict model) -- no canonical full-Rules frame is invented, even though Rules has 113 top-level fields (C8-6 draft §2.1); every key present is copied deeply, every key absent stays absent, because in the open-dict model "absent" IS the Java default.',
    'The arc Json round-trip drops transient/static fields INSIDE nested objects (MapObjectives parents/children/editorX/Y/depFinished/arrayIndex/fetchedText/fetchedRegion, MapObjectives.java:189-199, 743, 852, 1084, 1217, 1283) -- those arrive already dropped in the input rules_state frame; copy() does not re-derive or re-drop them, it duplicates the frame as given.',
    'Content refs change representation through the round-trip (Sector -> "planet-id", Planet -> name, Color -> hex string, Team -> id, ItemStack -> {"item", "amount"}, MusicContainer -> name; JsonIO.java:97-300+) -- the input frame already carries those representations; copy() passes them through verbatim and never re-serializes them.',
    'TeamRules is a custom JsonSerializable: its write emits only non-null entries keyed by team id (Rules.java, TeamRules.write/read) -- a sparse "teams" dict in the input frame is copied as-is; absent team entries stay absent in the copy, exactly as the Java round-trip leaves them out.',
    'Rules.copy() Windows Godot proof -- debt in GOAL.md section 5: the N2505 proof runs headless on Linux here and waits for a Windows Godot run.',
]


def definitions():
    def a(typ, expr, rule, source=RULES, **extra):
        return backed(typ, source, expr, rule, **extra)

    copy_inputs = {
        'rules_state': a('Dictionary', '    public Rules copy(){', 'The ruleset being copied (Rules.java:244-246, `public Rules copy(){ return JsonIO.copy(this); }`): the open rules_state Dictionary (the N2098 open-dict model) -- any keys its producer slices wrote (mode flags, env, multipliers, teams, spawns, sector, colors, tags, ...) -- GD returns a deep duplicate of this dict, never mutating it.'),
    }
    copy_outputs = {
        'copy': a('Dictionary', '        return JsonIO.copy(this);', 'The copied ruleset (Rules.java:245, `return JsonIO.copy(this);` -- JsonIO.copy(T) = read(object.getClass(), write(object)), JsonIO.java:75-77): a deep duplicate of the input rules_state (duplicate(true)) -- every key present copied deeply, every key absent stays absent -- returned in the one-key envelope {"copy": ...}.'),
    }
    return copy_inputs, copy_outputs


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
    copy_inputs, copy_outputs = definitions()

    entries = [
        ('N2505', COPY_OWNER, 'source_rules_copy_state', RULES, 'mindustry.game.Rules', JAVA_METHOD, copy_inputs, copy_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Rules.copy() state from Rules.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Rules.copy() state from Rules.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2505'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2505', dict(status='done', java_source=RULES, java_class='mindustry.game.Rules', java_method=JAVA_METHOD, godot_owner=COPY_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2505'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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
