"""Register Version.isAtLeast(String) (N2552).

Version.isAtLeast(String) (Version.java:59-61)
is one slice (batch C8-9 slot B): a pure delegate --
return isAtLeast(build, revision, str); -- into the
3-arg overload (N2548, already pushed, GD
source_version_is_at_least_state at
SourceVersionState.gd:76). build and revision are the
Version static fields, passed here as parameters
(current_build/current_revision), the same shape as
buildString (N2549) and combined (N2550), whose
static fields are parameters too. NO logic is copied:
the guard (build <= 0 || str == null || str.isEmpty()
-> true), the first-dot rule, the branch asymmetry
and the arc Strings.parseInt semantics all live in
the callee (N2548). If the callee's GD changes, this
delegate follows it with no edit of its own.

The slice is CLEAN -- no twin-register: the
signature `Version.isAtLeast(String)` is 0-hit in
the ledger (only N2548 mentions `Version.isAtLeast`,
the 3-arg overload itself, which is the callee, not
an owner of this body), the body line `return
isAtLeast(build, revision, str);` is 0-hit in every
slice's exact_exprs, the registry key
`version_is_at_least_string` is 0-hit, the GD symbol
is 0-hit, and no slice's deferred_exprs reserves
this method. The closing `    }` in EXACT_EXPRS is
a generic literal shared by many slices (precedent:
N2548/N2549/N2550/N2551 all carry it) -- not a twin.

One GD function on SourceVersionState.gd (home of
the Version class), placed BEFORE the 3-arg function
in Java order (Version.java 59 precedes 64). One
slice source: Version.java.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
VERSION = 'core/src/mindustry/core/Version.java'
PROOF = '/root/C08VersionIsAtLeastStringProof'
IS_AT_LEAST_STRING_OWNER = 'SourceVersionState.source_version_is_at_least_string_state'
TESTS = ['test_c08_version_is_at_least_string_registration', 'test_all_c08_version_is_at_least_string_input_evidence_is_exact', 'test_version_is_at_least_string_state', 'test_reference_graph_and_actual_c08_version_is_at_least_string']
# The slice source the N2552 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/core/Version.java',
]
EXACT_EXPRS = [
    '    public static boolean isAtLeast(String str){',
    '        return isAtLeast(build, revision, str);',
    '    }',
]
JAVA_METHOD = 'Version.isAtLeast(String)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Pure delegate into N2548 (Version.java:60): `return isAtLeast(build, revision, str);` -- NO logic is copied into this slice. The guard, the first-dot rule, the branch asymmetry and the arc Strings.parseInt semantics all live in source_version_is_at_least_state (N2548, SourceVersionState.gd). If the callee changes, this delegate follows it with no edit of its own.',
    'build/revision are the Version static fields, passed as precomputed inputs (current_build/current_revision) -- the same shape as buildString (N2549) and combined (N2550), whose static fields are parameters too. The proof drives the function with synthetic values; no live game state is read.',
    'Null/empty string behavior is inherited from the callee N2548: its guard (Version.java:65) returns true when str is null or empty, and this slice adds no null handling of its own -- the version_string parameter is passed through untouched.',
    'Version.init() (which populates build/revision from version.properties) is NOT ported as its own slice: it is IO (reads a properties file), left for a later data/systems batch. This slice takes build/revision as inputs and does not depend on init() having run.',
    'Version.isAtLeast(String) Windows Godot proof -- debt in GOAL.md section 5: the N2552 proof runs headless on Linux here and waits for a Windows Godot run.',
]


def definitions():
    def a(typ, expr, rule, source=VERSION, **extra):
        return backed(typ, source, expr, rule, **extra)

    is_at_least_string_inputs = {
        'current_build': a('int', '        return isAtLeast(build, revision, str);', 'The current build number to compare against (Version.java:60, the Version static field `build` passed as the first argument of the delegate call `isAtLeast(build, revision, str)`; the callee N2548 returns true when build <= 0, before any parse -- even when str is null or empty).'),
        'current_revision': a('int', '        return isAtLeast(build, revision, str);', 'The current revision number to compare against (Version.java:60, the Version static field `revision` passed as the second argument of the delegate call `isAtLeast(build, revision, str)`; the callee N2548 only consults it in the dotted branch, when build == major, as `revision >= minor` (:71)).'),
        'version_string': a('String', '    public static boolean isAtLeast(String str){', 'The version string to test (Version.java:59, the parameter `str` of isAtLeast(String), nullable -- passed through untouched to the callee N2548, whose guard at :65 returns true when str is null or empty; otherwise it is split at the first dot (:67) and its parts are parsed with arc Strings.parseInt (:70, :73)).'),
    }
    is_at_least_string_outputs = {
        'is_at_least': a('bool', '        return isAtLeast(build, revision, str);', 'Whether the current build/revision are at least the version string (Version.java:60, the boolean returned by the delegate call to isAtLeast(int, int, String); the callee returns true from its guard (:65), `build > major || (build == major && revision >= minor)` in the dotted branch (:71), or `build >= Strings.parseInt(str, 0)` in the no-dot branch (:73)).'),
    }
    return is_at_least_string_inputs, is_at_least_string_outputs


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
    is_at_least_string_inputs, is_at_least_string_outputs = definitions()

    entries = [
        ('N2552', IS_AT_LEAST_STRING_OWNER, 'source_version_is_at_least_string_state', VERSION, 'mindustry.core.Version', JAVA_METHOD, is_at_least_string_inputs, is_at_least_string_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Version.isAtLeast(String) state from Version.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Version.isAtLeast(String) state from Version.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2552'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2552', dict(status='done', java_source=VERSION, java_class='mindustry.core.Version', java_method=JAVA_METHOD, godot_owner=IS_AT_LEAST_STRING_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2552'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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
