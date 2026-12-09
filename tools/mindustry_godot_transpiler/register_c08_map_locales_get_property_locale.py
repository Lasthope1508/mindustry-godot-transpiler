"""Register MapLocales.getProperty(String, String) (N2656, bundled).

MapLocales.getProperty(String, String)
(MapLocales.java:56-61) is one of the six bundled
maps/type compute methods of N2656 (batch C8-36
SLOT-B5, Tier B, MIRROR):
    private String getProperty(String locale, String key){
        if(!containsProperty(locale, key)){
            if(containsProperty("en", key)) return get("en").get(key);
            return "???" + key + "???";
        }
        return get(locale).get(key);
    }
on `public class MapLocales extends ObjectMap<String,
StringMap> implements JsonSerializable`
(MapLocales.java:12). Frame: the explicit-locale
fallback chain on precomputed strings -- the given
locale, then English, else "???" + key + "???" --
never the live MapLocales, and with NO bundle
branch (unlike the 1-arg overload). Private in
Java -- ported as a GD function anyway, with the
`_locale` suffix on the GD symbol to keep the two
overloads apart (the readAbilities `_array`
precedent, N2654). GD home:
SourceContentRegistryRuntimeState.gd (mirror --
MapLocales lives in type/, so the merged N2656
contract mirrors into the type JSONs).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD 86aa152d (2026-12-10)
that the java_method is 0-hit in the ledger
(whitespace-normalized, `(` terminator),
the decl+return pair is 0-hit in every slice's
exact_exprs, the registry has 0
`source_map_locales_get_property_locale_state`
symbols and the GD symbol is 0-hit before this
slice. The shared `return "???" + key + "???";`
line is also an exact_expr of the 1-arg
getProperty in this SAME slice -- a shared
generic literal, not a twin (the pair decides,
the N2493 precedent), and the decls differ
(private + 2-arg vs public + 1-arg).

Bundled-slice note: this script registers ONLY
MapLocales.getProperty(String, String). The other
five methods of the bundle have their own register
scripts and merge into the SAME N2656 ledger entry
(combined java_method / godot_owner /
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
PROOF = '/root/C08MapLocalesGetPropertyLocaleProof'
OWNER = 'SourceContentRegistryRuntimeState.source_map_locales_get_property_locale_state'
TESTS = ['test_c08_map_locales_get_property_locale_registration', 'test_all_c08_map_locales_get_property_locale_input_evidence_is_exact', 'test_map_locales_get_property_locale_state', 'test_reference_graph_and_actual_c08_map_locales_get_property_locale']
# The slice sources the N2656 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/type/MapLocales.java',
]
DECL = '    private String getProperty(String locale, String key){'
FORMULA = '        if(!containsProperty(locale, key)){'
EXACT_EXPRS = ['    private String getProperty(String locale, String key){', '        if(!containsProperty(locale, key)){', '            if(containsProperty("en", key)) return get("en").get(key);', '            return "???" + key + "???";', '        return get(locale).get(key);', 'public class MapLocales extends ObjectMap<String, StringMap> implements JsonSerializable{']
JAVA_METHOD = 'MapLocales.getProperty(String, String)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'MapLocales.getProperty(String, String) Windows Godot proof -- debt in GOAL.md section 5: the N2656 proof runs headless on Linux here and waits for a Windows Godot run.',
    'MapLocales.getProperty(String, String) is CLEAN, verified by the main thread (2026-12-10, HEAD 86aa152d): java_method 0-hit (whitespace-normalized, `(` terminator), the decl+return pair 0-hit in ledger exact_exprs, the registry has 0 `source_map_locales_get_property_locale_state` symbols before this slice, and the GD symbol is 0-hit. No twin-register needed. The shared `return "???" + key + "???";` line is also an exact_expr of the 1-arg getProperty in this SAME slice -- a shared generic literal, not a twin (the pair decides, the N2493 precedent).',
    'Frame (C8-30 SLOT-B5): The frame supplies the fallback-chain inputs precomputed -- `in_locale` + `locale_value` (the explicit-locale lookup), `in_english` + `english_value` (the "en" lookup), and `key` for the "???" marker; GD only picks between them in Java order, never the live MapLocales. There is no bundle branch here, unlike the 1-arg overload.',
    'Bundled-slice note: this script registers ONLY MapLocales.getProperty(String, String). The other five maps/type compute methods of the N2656 bundle have their own register scripts and merge into the SAME N2656 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'Caller note: getFormatted (MapLocales.java:73-93, same slice) calls this 2-arg overload for both the "en" and currentLocale() resolutions -- the resolution is precomputed into its base_text frame input, and this port models the overload itself.',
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
        'in_locale': a('bool', FORMULA, 'Whether the key is present in the given locale (MapLocales.java:57, the containsProperty(locale, key) lookup, precomputed).'),
        'locale_value': a('String', '        return get(locale).get(key);', 'The given-locale value of the key (MapLocales.java:60), precomputed; only used when in_locale is true.'),
        'in_english': a('bool', '            if(containsProperty("en", key)) return get("en").get(key);', 'Whether the key is present in the English fallback (MapLocales.java:58), precomputed.'),
        'english_value': a('String', '            if(containsProperty("en", key)) return get("en").get(key);', 'The English value of the key (MapLocales.java:58), precomputed; only used when in_english is true.'),
        'key': a('String', '            return "???" + key + "???";', 'The lookup key (MapLocales.java:59), used for the "???" missing marker.'),
    }
    method_outputs = {
        'property': a('String', '        return get(locale).get(key);', 'The resolved property (MapLocales.java:58-60): given-locale value, English value, or the "???" marker; never null.')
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
        ('N2656', OWNER, 'source_map_locales_get_property_locale_state', JAVA_FILE, 'mindustry.type.MapLocales', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed MapLocales.getProperty(String, String) state from MapLocales.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed MapLocales.getProperty(String, String) state from MapLocales.java.'))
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
