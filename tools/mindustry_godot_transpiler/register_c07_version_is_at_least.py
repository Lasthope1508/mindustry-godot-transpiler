"""Register Version.isAtLeast(int, int, String) (N2548).

Version.isAtLeast(int, int, String) (Version.java:64-74)
is one slice (batch C8-8 slot A, the first Phase-2
batch): a pure function -- if(build <= 0 || str == null
|| str.isEmpty()) return true; otherwise split str at
the FIRST '.' and compare build/revision against the
parsed major/minor with arc Strings.parseInt(String,
int) semantics (arc Strings.java:506-560). The no-dot
branch returns build >= parse(str); the dotted branch
returns build > major || (build == major && revision >=
minor). The whole Version class had never been touched
by any slice before this one (substring `Version.` in
every java_method of the ledger = 0-hit), so this slice
is CLEAN -- no twin-register, no deferred reserves it.

The callee Strings.parseInt(String, int) (arc) is NOT
ported as its own slice, so it is NOT a precomputed
input: the parse IS the core logic of this method, and
the GD file carries a local helper _strings_parse_int
that reproduces the arc semantics exactly
(Strings.java:506-560 -- leading +/- accepted, any
non-digit -> default, empty/sign-alone -> default,
int32 overflow -> default; precedent: the local semantic
helpers _java_float_string N2492 and _float32_bits
N2496). build/revision are parameters of the method
itself (not static fields of another class), so no
extra frame input is needed.

Traps, all pinned by the proof (draft C8-8 §1): (a)
the guard build <= 0 returns true EVEN when str is
null or empty -- the short-circuit order of the guard
(first, all three conditions) must be kept; (b)
indexOf('.') is the FIRST dot -- "120.1.2" parses
minor from "1.2" (fails -> 0), "120." parses minor
from "" (-> 0), ".5" parses major from "" (-> 0);
(c) arc parseInt differs from GDScript int(): " 120"
(leading space) -> default 0, "+120" -> 120, a
12-digit overflow -> default 0; (d) the branches are
NOT symmetric -- the no-dot branch compares build >=
parse(str) (with =), while the dotted branch compares
revision >= minor only when build == major.

One GD function on the NEW file SourceVersionState.gd
(home of the Version class -- grep `source_version_`
in src/game was 0-hit before this slice), placed
after the local helper _strings_parse_int. The later
Version slots (buildString N2549, combined N2550) are
inserted after it in Java order (Version.java 76 and
81 follow 64). One slice source: Version.java.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
VERSION = 'core/src/mindustry/core/Version.java'
PROOF = '/root/C07VersionIsAtLeastProof'
IS_AT_LEAST_OWNER = 'SourceVersionState.source_version_is_at_least_state'
TESTS = ['test_c07_version_is_at_least_registration', 'test_all_c07_version_is_at_least_input_evidence_is_exact', 'test_version_is_at_least_state', 'test_reference_graph_and_actual_c07_version_is_at_least']
# The slice source the N2548 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/core/Version.java',
]
EXACT_EXPRS = [
    '    public static boolean isAtLeast(int build, int revision, String str){',
    '        if(build <= 0 || str == null || str.isEmpty()) return true;',
    "        int dot = str.indexOf('.');",
    '        if(dot != -1){',
    '            int major = Strings.parseInt(str.substring(0, dot), 0), minor = Strings.parseInt(str.substring(dot + 1), 0);',
    '            return build > major || (build == major && revision >= minor);',
    '        }else{',
    '            return build >= Strings.parseInt(str, 0);',
    '        }',
    '    }',
]
JAVA_METHOD = 'Version.isAtLeast(int, int, String)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Callee Strings.parseInt(String, int) is NOT ported as its own slice (arc Strings.java:506-560): the GD file carries the local helper _strings_parse_int reproducing the arc semantics exactly -- leading +/- accepted, any non-digit -> default, empty/sign-alone -> default, int32 overflow -> default. The parse is the core logic of isAtLeast itself, so it is not a precomputed input (precedent: the local semantic helpers _java_float_string N2492 and _float32_bits N2496). If a later slice ports Strings.parseInt as a GD function, this helper stays as the local semantic copy of this slice.',
    'Guard short-circuit order (Version.java:65): `if(build <= 0 || str == null || str.isEmpty()) return true;` -- build <= 0 returns true EVEN when str is null or empty; the guard is evaluated first, all three conditions together, before any parse. The GD function keeps the same order with GDScript `or` short-circuit.',
    'First-dot rule (Version.java:67-71): indexOf(.) is the FIRST dot, so "120.1.2" parses minor from "1.2" (fails -> default 0), "120." parses minor from "" (-> 0), and ".5" parses major from "" (-> 0). The substrings are taken from the same str with the same dot index.',
    'Branch asymmetry (Version.java:71-73): the dotted branch returns `build > major || (build == major && revision >= minor)` while the no-dot branch returns `build >= Strings.parseInt(str, 0)` -- the no-dot comparison has the `=` on build, the dotted one has it on revision only when build == major. The two branches are pinned separately.',
    'Version.isAtLeast(int, int, String) Windows Godot proof -- debt in GOAL.md section 5: the N2548 proof runs headless on Linux here and waits for a Windows Godot run.',
]


def definitions():
    def a(typ, expr, rule, source=VERSION, **extra):
        return backed(typ, source, expr, rule, **extra)

    is_at_least_inputs = {
        'build': a('int', '        if(build <= 0 || str == null || str.isEmpty()) return true;', 'The build number to compare against (Version.java:64, the first parameter of isAtLeast(int, int, String); the guard at :65 returns true when build <= 0, before any parse -- even when str is null or empty).'),
        'revision': a('int', '            return build > major || (build == major && revision >= minor);', 'The revision number to compare against (Version.java:64, the second parameter of isAtLeast(int, int, String); only consulted in the dotted branch, when build == major, as `revision >= minor` (:71)).'),
        'version_string': a('String', "        int dot = str.indexOf('.');", 'The version string to test (Version.java:64, the third parameter `str`, nullable -- the guard at :65 returns true when str is null or empty; otherwise str is split at the first dot (:67) and its parts are parsed with arc Strings.parseInt (:70, :73)).'),
    }
    is_at_least_outputs = {
        'is_at_least': a('bool', '            return build > major || (build == major && revision >= minor);', 'Whether the given build/revision are at least the version string (Version.java:71, the dotted-branch return `build > major || (build == major && revision >= minor)`; the no-dot branch at :73 returns `build >= Strings.parseInt(str, 0)`; the guard at :65 returns true).'),
    }
    return is_at_least_inputs, is_at_least_outputs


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
    is_at_least_inputs, is_at_least_outputs = definitions()

    entries = [
        ('N2548', IS_AT_LEAST_OWNER, 'source_version_is_at_least_state', VERSION, 'mindustry.core.Version', JAVA_METHOD, is_at_least_inputs, is_at_least_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Version.isAtLeast(int, int, String) state from Version.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Version.isAtLeast(int, int, String) state from Version.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2548'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2548', dict(status='done', java_source=VERSION, java_class='mindustry.core.Version', java_method=JAVA_METHOD, godot_owner=IS_AT_LEAST_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2548'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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
