"""Register MapLocales.getFormatted(String, Object...) (N2656, bundled).

MapLocales.getFormatted(String, Object...)
(MapLocales.java:73-93) is one of the six bundled
maps/type compute methods of N2656 (batch C8-36
SLOT-B5, Tier B, MIRROR):
    public String getFormatted(String key, Object... args){
        StringBuilder result = new StringBuilder();
        if(!containsProperty(currentLocale(), key)){
            if(containsProperty("en", key)){
                result.append(getProperty("en", key));
            }else{
                return "???" + key + "???";
            }
        }else{
            result.append(getProperty(currentLocale(), key));
        }

        for(var arg : args){
            int placeholderIndex = result.indexOf("@");

            if(placeholderIndex == -1) break;

            result.replace(placeholderIndex, placeholderIndex + 1, arg.toString());
        }

        return result.toString();
    }
on `public class MapLocales extends ObjectMap<String,
StringMap> implements JsonSerializable`
(MapLocales.java:12). Frame: the `@` template
substitution on precomputed strings -- the resolved
property pattern comes in as base_text (the
getProperty resolution -- currentLocale/"en"/"???"
-- is precomputed, and the 2-arg getProperty port
in this same slice models it); GD replaces each
"@" with the next arg in order, breaking when no
"@" is left. GD home:
SourceContentRegistryRuntimeState.gd (mirror --
MapLocales lives in type/, so the merged N2656
contract mirrors into the type JSONs).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD 86aa152d (2026-12-10)
that the java_method is 0-hit in the ledger
(whitespace-normalized, `(` terminator),
the decl+return pair is 0-hit in every slice's
exact_exprs, the registry has 0
`source_map_locales_get_formatted_state` symbols
and the GD symbol is 0-hit before this slice.

Bundled-slice note: this script registers ONLY
MapLocales.getFormatted(String, Object...). The
other five methods of the bundle have their own
register scripts and merge into the SAME N2656
ledger entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the N1800/N2585
precedent); the merge is idempotent and order
preserving, so the scripts run in bundle order
and any single run leaves the entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/MapLocales.java'
PROOF = '/root/C08MapLocalesGetFormattedProof'
OWNER = 'SourceContentRegistryRuntimeState.source_map_locales_get_formatted_state'
TESTS = ['test_c08_map_locales_get_formatted_registration', 'test_all_c08_map_locales_get_formatted_input_evidence_is_exact', 'test_map_locales_get_formatted_state', 'test_reference_graph_and_actual_c08_map_locales_get_formatted']
# The slice sources the N2656 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/type/MapLocales.java',
]
DECL = '    public String getFormatted(String key, Object... args){'
FORMULA = '        for(var arg : args){'
EXACT_EXPRS = ['    public String getFormatted(String key, Object... args){', '        StringBuilder result = new StringBuilder();', '                result.append(getProperty("en", key));', '            result.append(getProperty(currentLocale(), key));', '        for(var arg : args){', '            int placeholderIndex = result.indexOf("@");', '            if(placeholderIndex == -1) break;', '            result.replace(placeholderIndex, placeholderIndex + 1, arg.toString());', '        return result.toString();', 'public class MapLocales extends ObjectMap<String, StringMap> implements JsonSerializable{']
JAVA_METHOD = 'MapLocales.getFormatted(String, Object...)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'MapLocales.getFormatted(String, Object...) Windows Godot proof -- debt in GOAL.md section 5: the N2656 proof runs headless on Linux here and waits for a Windows Godot run.',
    'MapLocales.getFormatted(String, Object...) is CLEAN, verified by the main thread (2026-12-10, HEAD 86aa152d): java_method 0-hit (whitespace-normalized, `(` terminator), the decl+return pair 0-hit in ledger exact_exprs, the registry has 0 `source_map_locales_get_formatted_state` symbols before this slice, and the GD symbol is 0-hit. No twin-register needed.',
    'Frame (C8-30 SLOT-B5): The frame supplies the resolved property pattern as `base_text` (the getProperty resolution is precomputed -- the 2-arg getProperty port in this same slice models it) and the substitution values as `args` (precomputed arg strings); GD replaces each "@" with the next arg in order and breaks when no "@" is left, exactly like the Java loop.',
    'Bundled-slice note: this script registers ONLY MapLocales.getFormatted(String, Object...). The other five maps/type compute methods of the N2656 bundle have their own register scripts and merge into the SAME N2656 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'Substitution edge: Java StringBuilder.replace swaps exactly ONE "@" char per arg (placeholderIndex..placeholderIndex+1); GD rebuilds the string with substr around the found index, one "@" per arg -- a value containing "@" is inserted verbatim and is never re-scanned, because find() runs on the already-built prefix each iteration.',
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
        'base_text': a('String', '            result.append(getProperty(currentLocale(), key));', 'The resolved property pattern (MapLocales.java:82-84): the getProperty(currentLocale(), key) / getProperty("en", key) resolution, precomputed as a String.'),
        'args': a('Array', FORMULA, 'The substitution values (MapLocales.java:86, the vararg args), precomputed as an Array of Strings; each replaces the next "@" in order.'),
    }
    method_outputs = {
        'formatted': a('String', '        return result.toString();', 'The formatted string (MapLocales.java:93): base_text with each "@" replaced by the next arg; extra args ignored once no "@" is left.')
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
        ('N2656', OWNER, 'source_map_locales_get_formatted_state', JAVA_FILE, 'mindustry.type.MapLocales', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed MapLocales.getFormatted(String, Object...) state from MapLocales.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed MapLocales.getFormatted(String, Object...) state from MapLocales.java.'))
        all_names.extend(names)

    # The N2656 ledger entry is shared by the six bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2656', {})
    source_symbols.upsert_source_slice(GODOT, 'N2656', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.MapLocales'),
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
