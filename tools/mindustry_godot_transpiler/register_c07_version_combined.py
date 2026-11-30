"""Register Version.combined() (N2550).

Version.combined() (Version.java:81-86)
is one slice (batch C8-8 slot C, the third Phase-2
batch): a pure function -- build == -1 ? "custom
build" : (type.equals("official") ? modifier : type)
+ " build " + build + (revision == 0 ? "" : "." +
revision) + (commitHash.equals("unknown") ? "" :
" (" + commitHash + ")"), with Java int-to-string
concat, no padding. type/modifier/build/revision/
commitHash are the Version static fields, passed here
as parameters (the same shape as isAtLeast N2548 and
buildString N2549). The method itself is 0-hit in the
ledger (exact_exprs and java_method), so this slice is
CLEAN -- no twin-register, no deferred reserves it.

Traps, all pinned by the proof (draft C8-8 §3): (a)
the custom branch is build == -1 EXACTLY -- build -2
takes the long branch, unlike buildString (N2549)
which checks build < 0; (b) the label is modifier
when type == "official", otherwise type; (c) revision
== 0 means NO suffix, so (official, alpha, 120, 0,
unknown) -> "alpha build 120"; a negative revision
still takes the suffix branch (the ternary tests
revision == 0 only); (d) commitHash is appended only
when it is not "unknown", as " (" + commitHash + ")";
(e) Java int-to-string concat has no padding --
(7, 3) -> "7.3", not "07.03" (GDScript str(int) is
the same plain decimal).

One GD function on the existing file
SourceVersionState.gd (opened by N2548), placed after
source_version_build_string_state in Java order
(Version.java 81 follows 76). One slice source:
Version.java.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
VERSION = 'core/src/mindustry/core/Version.java'
PROOF = '/root/C07VersionCombinedProof'
COMBINED_OWNER = 'SourceVersionState.source_version_combined_state'
TESTS = ['test_c07_version_combined_registration', 'test_all_c07_version_combined_input_evidence_is_exact', 'test_version_combined_state', 'test_reference_graph_and_actual_c07_version_combined']
# The slice source the N2550 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/core/Version.java',
]
EXACT_EXPRS = [
    '    public static String combined(){',
    '        if(build == -1){',
    '            return "custom build";',
    '        }',
    '        return (type.equals("official") ? modifier : type) + " build " + build + (revision == 0 ? "" : "." + revision) + (commitHash.equals("unknown") ? "" : " (" + commitHash + ")");',
    '    }',
]
JAVA_METHOD = 'Version.combined()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Custom branch is build == -1 exactly (Version.java:82): `if(build == -1) return "custom build";` -- build -2 takes the long branch, unlike buildString (N2549) which checks `build < 0`. The GD function keeps the `== -1` test, not a `< 0` test, pinned by the proof (-2, 0) -> "alpha build -2".',
    'Label rule (Version.java:85): `(type.equals("official") ? modifier : type)` -- the label is modifier when type == "official", otherwise type itself. The GD function keeps the `type == "official"` test, pinned by the proof (official, alpha) -> "alpha build ..." and (beta, alpha) -> "beta build ...".',
    'Revision-0 no-suffix rule (Version.java:85): `revision == 0 ? "" : "." + revision` -- revision == 0 means NO suffix, so (official, alpha, 120, 0, unknown) -> "alpha build 120". A negative revision still takes the suffix branch (the ternary tests revision == 0 only), so (120, -1) -> "120.-1" in the long branch.',
    'Commit-hash suffix rule (Version.java:85): `(commitHash.equals("unknown") ? "" : " (" + commitHash + ")")` -- the hash is appended only when it is not "unknown", as " (" + commitHash + ")". The GD function keeps the `commit_hash == "unknown"` test, pinned by the proof.',
    'Version.combined() Windows Godot proof -- debt in GOAL.md section 5: the N2550 proof runs headless on Linux here and waits for a Windows Godot run.',
]

LONG_RETURN = '        return (type.equals("official") ? modifier : type) + " build " + build + (revision == 0 ? "" : "." + revision) + (commitHash.equals("unknown") ? "" : " (" + commitHash + ")");'


def definitions():
    def a(typ, expr, rule, source=VERSION, **extra):
        return backed(typ, source, expr, rule, **extra)

    combined_inputs = {
        'type': a('String', LONG_RETURN, 'The version type to render (Version.java:85, the Version static field `type`; type.equals("official") picks modifier as the label, otherwise type itself is the label).'),
        'modifier': a('String', LONG_RETURN, 'The version modifier to render (Version.java:85, the Version static field `modifier`; used as the label only when type == "official").'),
        'build': a('int', '        if(build == -1){', 'The build number to render (Version.java:82, the Version static field `build`; build == -1 returns "custom build", otherwise the decimal build follows " build ").'),
        'revision': a('int', LONG_RETURN, 'The revision number to render (Version.java:85, the Version static field `revision`; revision == 0 means no suffix, otherwise "." + revision is appended after the build).'),
        'commit_hash': a('String', LONG_RETURN, 'The commit hash to render (Version.java:85, the Version static field `commitHash`; appended as " (" + commitHash + ")" only when it is not "unknown").'),
    }
    combined_outputs = {
        'combined': a('String', LONG_RETURN, 'The menu version string without colors (Version.java:81-86, the whole method: "custom build" when build == -1, otherwise label + " build " + build + (revision == 0 ? "" : "." + revision) + (commitHash.equals("unknown") ? "" : " (" + commitHash + ")") with Java int-to-string concat, no padding).'),
    }
    return combined_inputs, combined_outputs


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
    combined_inputs, combined_outputs = definitions()

    entries = [
        ('N2550', COMBINED_OWNER, 'source_version_combined_state', VERSION, 'mindustry.core.Version', JAVA_METHOD, combined_inputs, combined_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Version.combined() state from Version.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Version.combined() state from Version.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2550'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2550', dict(status='done', java_source=VERSION, java_class='mindustry.core.Version', java_method=JAVA_METHOD, godot_owner=COMBINED_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2550'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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
