"""Register CrashHandler.getMatches(String, String) (N2661, bundled).

CrashHandler.getMatches(String, String) (CrashHandler.java:139-151) is
the second of the five bundled methods of N2661 (batch C8-37
SLOT-B10, Tier B: net/misc x5):
    private static int getMatches(String name1, String name2){
        String[] arr1 = name1.split("\\."), arr2 = name2.split("\\.");
        int matches = 0;
        for(int i = 0; i < Math.min(arr1.length, arr2.length); i++){

            if(!arr1[i].equals(arr2[i])){
                return i;
            }else if(!arr1[i].matches("net|org|com|io")){ //ignore common domain prefixes, as that's usually not enough to call something a "match"
                matches ++;
            }
        }
        return matches;
    }
on `public class CrashHandler` (CrashHandler.java:20).
Frame (C8-30 SLOT-B10): the frame supplies the two dotted names
precomputed. GD returns the match count in the envelope. Java
String.split drops trailing empty segments; a trailing dot never
changes the result (the loop bound is the shorter length and the
empty segment only sits at or past it), so GD splits plainly --
except the both-empty pair, where Java's split is [""] (length 1)
and scores 1 while a plain GD split scores 0: GD pins the Java
result directly. `String.matches("net|org|com|io")` is a FULL
match, so GD checks segment equality against the four words.
GD home: SourceNetState.gd (mirror -- the bundle's
java_source contains "/type/" via UnitType, so the
merged contract mirrors into the type JSONs).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD 46d47f99 (2026-12-10)
that the java_method is 0-hit in the ledger
(whitespace-normalized, "(" terminator), the decl+return pair
is 0-hit in every slice's exact_exprs, the
registry has no sibling symbol for this
method and the GD symbol is 0-hit before this
slice.

Bundled-slice note: this script registers ONLY
CrashHandler.getMatches(String, String). The other four methods of
the bundle have their own register scripts and
merge into the SAME N2661 ledger entry
(combined java_method / godot_owner /
runtime_proof joined with "; ", the
N1800/N2585 precedent); the merge is idempotent
and order preserving, so the scripts run in
bundle order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/CrashHandler.java'
PROOF = '/root/C08CrashHandlerGetMatchesProof'
OWNER = 'SourceNetState.source_crash_handler_get_matches_state'
TESTS = [
    'test_c08_crash_handler_get_matches_registration',
    'test_all_c08_crash_handler_get_matches_input_evidence_is_exact',
    'test_crash_handler_get_matches_state',
    'test_reference_graph_and_actual_c08_crash_handler_get_matches'
]
# The slice sources the N2661 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/net/CrashHandler.java',
]
DECL = '    private static int getMatches(String name1, String name2){'
FORMULA = '        return matches;'
EXACT_EXPRS = [
    '    private static int getMatches(String name1, String name2){',
    '        String[] arr1 = name1.split("\\\\."), arr2 = name2.split("\\\\.");',
    '        int matches = 0;',
    '        for(int i = 0; i < Math.min(arr1.length, arr2.length); i++){',
    '            if(!arr1[i].equals(arr2[i])){',
    '                return i;',
    '            }else if(!arr1[i].matches("net|org|com|io")){ //ignore common domain prefixes, as that\'s usually not enough to call something a "match"',
    '                matches ++;',
    '        return matches;',
    'public class CrashHandler{',
]
JAVA_METHOD = 'CrashHandler.getMatches(String, String)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'CrashHandler.getMatches(String, String) Windows Godot proof -- debt in GOAL.md section 5: the N2661 proof runs headless on Linux here and waits for a Windows Godot run.',
    'CrashHandler.getMatches(String, String) is CLEAN, verified by the main thread (2026-12-10, HEAD 46d47f99): java_method 0-hit (whitespace-normalized, "(" terminator), the decl+return pair 0-hit in ledger exact_exprs, the registry has no sibling symbol and the GD symbol is 0-hit. No twin-register needed.',
    'Frame (C8-30 SLOT-B10): the frame supplies the two dotted names precomputed; GD returns the match count in the envelope. Java String.split drops trailing empty segments but a trailing dot never changes the result (the loop bound is the shorter length); the only divergence is the both-empty pair, where Java scores 1 and a plain GD split scores 0 -- GD pins the Java result directly.',
    'Bundled-slice note: this script registers ONLY CrashHandler.getMatches(String, String). The other four methods of the N2661 bundle have their own register scripts and merge into the SAME N2661 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'String.matches("net|org|com|io") (CrashHandler.java:146) is a FULL match -- only a segment exactly equal to net, org, com or io is ignored; GD checks segment equality, not a substring. The callee is getModCause in the same slice (CrashHandler.java:127).',
]


def _merge_combined(existing, own):
    parts = [part for part in (existing or '').split('; ') if part]
    if own not in parts:
        parts.append(own)
    return '; '.join(parts)


def _merge_list(existing, own_items):
    merged = list(existing or [])
    for item in own_items:
        if item not in merged:
            merged.append(item)
    return merged


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'name1': a('String', DECL, 'The first dotted name to compare (CrashHandler.java:139).'),
        'name2': a('String', DECL, 'The second dotted name to compare (CrashHandler.java:139).'),
    }
    method_outputs = {
        'matches': a('int', FORMULA, 'matches (CrashHandler.java:150): the count of equal leading dot-segments excluding net/org/com/io, or the first mismatch index when the names diverge (CrashHandler.java:144-148).'),
    }
    return method_inputs, method_outputs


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
    method_inputs, method_outputs = definitions()

    entries = [
        ('N2661', OWNER, 'source_crash_handler_get_matches_state', JAVA_FILE, 'mindustry.net.CrashHandler', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            if not keys:
                continue
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed CrashHandler.getMatches(String, String) state from CrashHandler.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed CrashHandler.getMatches(String, String) state from CrashHandler.java.'))
        all_names.extend(names)

    # The N2661 ledger entry is shared by the five bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2661', {})
    source_symbols.upsert_source_slice(GODOT, 'N2661', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.net.CrashHandler'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), OWNER),
        exact_exprs=_merge_list(existing.get('exact_exprs', []), EXACT_EXPRS),
        source_symbols=_merge_list(existing.get('source_symbols', []), all_names),
        tests=_merge_list(existing.get('tests', []), TESTS),
        runtime_proof=_merge_combined(existing.get('runtime_proof', ''), PROOF),
        deferred_exprs=_merge_list(existing.get('deferred_exprs', []), DEFERRED),
    ))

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
