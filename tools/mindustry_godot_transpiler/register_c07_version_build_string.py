"""Register Version.buildString() (N2549).

Version.buildString() (Version.java:76-78)
is one slice (batch C8-8 slot B, the second Phase-2
batch): a pure function -- build < 0 ? "custom" :
build + (revision == 0 ? "" : "." + revision), with
Java int-to-string concat, no padding. build/revision
are the Version static fields, passed here as
parameters (the same shape as isAtLeast N2548, whose
build and revision are method parameters). The method
itself is 0-hit in the ledger (exact_exprs and
java_method), so this slice is CLEAN -- no
twin-register, no deferred reserves it.

Traps, all pinned by the proof (draft C8-8 §2): (a)
the condition is build < 0 -- EVERY negative build
returns "custom", unlike combined() (Version.java:81,
N2550) which checks build == -1 exactly, so build -2
takes the long branch there but "custom" here; (b)
build = 0 returns "0", NOT "custom" -- only negatives
are custom; (c) revision == 0 means NO suffix, so
(120, 0) -> "120"; (d) a negative revision still takes
the suffix branch (the ternary tests revision == 0
only), so (120, -1) -> "120.-1"; (e) Java int-to-string
concat has no padding -- (7, 3) -> "7.3", not
"07.03" (GDScript str(int) is the same plain decimal).

One GD function on the existing file
SourceVersionState.gd (opened by N2548), placed after
source_version_is_at_least_state in Java order
(Version.java 76 follows 64; combined N2550 at 81
follows this one). One slice source: Version.java.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
VERSION = 'core/src/mindustry/core/Version.java'
PROOF = '/root/C07VersionBuildStringProof'
BUILD_STRING_OWNER = 'SourceVersionState.source_version_build_string_state'
TESTS = ['test_c07_version_build_string_registration', 'test_all_c07_version_build_string_input_evidence_is_exact', 'test_version_build_string_state', 'test_reference_graph_and_actual_c07_version_build_string']
# The slice source the N2549 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/core/Version.java',
]
EXACT_EXPRS = [
    '    public static String buildString(){',
    '        return build < 0 ? "custom" : build + (revision == 0 ? "" : "." + revision);',
    '    }',
]
JAVA_METHOD = 'Version.buildString()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Any-negative rule (Version.java:77): `build < 0 ? "custom" : ...` -- EVERY negative build returns "custom", unlike combined() (Version.java:81, N2550) which checks `build == -1` exactly, so build -2 takes the long branch there but "custom" here. The GD function keeps the `< 0` test, not an `== -1` test.',
    'Build 0 is not custom (Version.java:77): build = 0 returns "0", not "custom" -- only negatives are custom. The GD function returns str(build) for build 0, pinned by the proof (0, 0) -> "0" and (0, 5) -> "0.5".',
    'Revision-0 no-suffix rule (Version.java:77): `revision == 0 ? "" : "." + revision` -- revision == 0 means NO suffix, so (120, 0) -> "120". A negative revision still takes the suffix branch (the ternary tests revision == 0 only), so (120, -1) -> "120.-1".',
    'Java int-to-string concat, no padding (Version.java:77): `build + ...` concatenates the decimal int with no padding -- (7, 3) -> "7.3", not "07.03". GDScript str(int) is the same plain decimal, pinned by the proof.',
    'Version.buildString() Windows Godot proof -- debt in GOAL.md section 5: the N2549 proof runs headless on Linux here and waits for a Windows Godot run.',
]


def definitions():
    def a(typ, expr, rule, source=VERSION, **extra):
        return backed(typ, source, expr, rule, **extra)

    build_string_inputs = {
        'build': a('int', '        return build < 0 ? "custom" : build + (revision == 0 ? "" : "." + revision);', 'The build number to render (Version.java:77, the Version static field `build`; the ternary returns "custom" when build < 0, otherwise the decimal build is the prefix of the result).'),
        'revision': a('int', '        return build < 0 ? "custom" : build + (revision == 0 ? "" : "." + revision);', 'The revision number to render (Version.java:77, the Version static field `revision`; revision == 0 means no suffix, otherwise "." + revision is appended after the build).'),
    }
    build_string_outputs = {
        'build_string': a('String', '        return build < 0 ? "custom" : build + (revision == 0 ? "" : "." + revision);', 'The version build string (Version.java:77, the whole ternary: "custom" when build < 0, otherwise build + (revision == 0 ? "" : "." + revision) with Java int-to-string concat, no padding).'),
    }
    return build_string_inputs, build_string_outputs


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
    build_string_inputs, build_string_outputs = definitions()

    entries = [
        ('N2549', BUILD_STRING_OWNER, 'source_version_build_string_state', VERSION, 'mindustry.core.Version', JAVA_METHOD, build_string_inputs, build_string_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Version.buildString() state from Version.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Version.buildString() state from Version.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2549'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2549', dict(status='done', java_source=VERSION, java_class='mindustry.core.Version', java_method=JAVA_METHOD, godot_owner=BUILD_STRING_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2549'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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
