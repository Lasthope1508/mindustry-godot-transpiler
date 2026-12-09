"""Register MapObjectives.ObjectiveMarker.fetchText(String) (N2658, bundled).

MapObjectives.ObjectiveMarker.fetchText(String) (MapObjectives.java:778-802)
is one of the six bundled game/objectives methods
of N2658 (batch C8-36 SLOT-B7, Tier B,
canonical-only):
    public static String fetchText(String text){
        if(text == null) return "";

        if(text.startsWith("@")){
            String key = text.substring(1);
            ...
            return UI.formatIcons(out);
        }else{
            return UI.formatIcons(text);
        }
    }
on `public static abstract class ObjectiveMarker`
(MapObjectives.java:741). Static. Locale/bundle
fallback chain + UI.formatIcons (ported N2641).
Frame: the locale/bundle resolution hands
precomputed strings (mobile_variant /
base_variant / bundle_mobile / bundle_base);
GD picks per the chain and applies formatIcons
via SourceUIState (the N2641 port) instead of
duplicating the icon tokenizer. GD home:
SourceMapObjectivesState.gd (canonical-only --
game/ has no "/type/" in java_source).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD ee5a852c (2026-12-10)
that the java_method is 0-hit in the ledger
(whitespace-normalized, `(` terminator),
the decl+return pair is 0-hit in every slice's
exact_exprs, the registry has 0
`source_map_objectives_objective_marker_fetch_text_state`
symbols and the GD symbol is 0-hit before this
slice.

Bundled-slice note: this script registers ONLY
MapObjectives.ObjectiveMarker.fetchText(String).
The other five methods of the bundle have their
own register scripts and merge into the SAME
N2658 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ",
the N1800/N2585 precedent); the merge is
idempotent and order preserving, so the scripts
run in bundle order and any single run leaves
the entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/MapObjectives.java'
PROOF = '/root/C08ObjectiveMarkerFetchTextProof'
OWNER = 'SourceMapObjectivesState.source_map_objectives_objective_marker_fetch_text_state'
TESTS = ['test_c08_objective_marker_fetch_text_registration', 'test_all_c08_objective_marker_fetch_text_input_evidence_is_exact', 'test_objective_marker_fetch_text_state', 'test_reference_graph_and_actual_c08_objective_marker_fetch_text']
# The slice sources the N2658 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/game/MapObjectives.java',
]
DECL = '        public static String fetchText(String text){'
FORMULA = '                return UI.formatIcons(out);'
EXACT_EXPRS = ['        public static String fetchText(String text){', '            if(text == null) return "";', '            if(text.startsWith("@")){', '                String key = text.substring(1);', '                return UI.formatIcons(out);', '    public static abstract class ObjectiveMarker implements JsonSerializable, Serializable{']
JAVA_METHOD = 'MapObjectives.ObjectiveMarker.fetchText(String)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'MapObjectives.ObjectiveMarker.fetchText(String) Windows Godot proof -- debt in GOAL.md section 5: the N2658 proof runs headless on Linux here and waits for a Windows Godot run.',
    'MapObjectives.ObjectiveMarker.fetchText(String) is CLEAN, verified by the main thread (2026-12-10, HEAD ee5a852c): java_method 0-hit (whitespace-normalized, `(` terminator), the decl+return pair 0-hit in ledger exact_exprs, the registry has 0 `source_map_objectives_objective_marker_fetch_text_state` symbols before this slice, and the GD symbol is 0-hit. No twin-register needed.',
    'Frame (C8-30 SLOT-B7): The frame supplies the text (nullable), the mobile flag, and the locale/bundle resolution precomputed (mobile_variant / base_variant / bundle_mobile / bundle_base); GD picks per the chain (mobile variant, then base variant, then bundle) and applies UI.formatIcons to the result.',
    'Bundled-slice note: this script registers ONLY MapObjectives.ObjectiveMarker.fetchText(String). The other five game/objectives methods of the N2658 bundle have their own register scripts and merge into the SAME N2658 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'formatIcons is applied by calling SourceUIState.source_ui_format_icons_state (the N2641 port) from the fetchText GD function, instead of duplicating the icon tokenizer in a second state file.',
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
        'text': a('String', DECL, 'The text to fetch (MapObjectives.java:778), nullable: null returns "".'),
        'mobile': a('boolean', '                if(mobile){', 'The mobile flag (MapObjectives.java:785): picks the mobile-variant branch of the chain.'),
        'mobile_variant': a('String', '                        state.mapLocales.getProperty(key + ".mobile") :', 'The precomputed getProperty(key + ".mobile") result (MapObjectives.java:788), or null when the locale has no mobile variant.'),
        'base_variant': a('String', '                        state.mapLocales.getProperty(key) :', 'The precomputed getProperty(key) result (MapObjectives.java:790), or null when the locale has no base variant.'),
        'bundle_mobile': a('String', '                        Core.bundle.get(key + ".mobile", Core.bundle.get(key));', 'The precomputed bundle fallback (MapObjectives.java:791): bundle.get(key + ".mobile", bundle.get(key)).'),
        'bundle_base': a('String', '                        Core.bundle.get(key);', 'The precomputed bundle fallback (MapObjectives.java:796): bundle.get(key).'),
        'icon_codes': a('Dictionary', FORMULA, 'The Iconc.codes table for UI.formatIcons (MapObjectives.java:798), precomputed.'),
        'unicode_strs': a('Dictionary', '                return UI.formatIcons(text);', 'The Fonts unicode-name fallback table for UI.formatIcons (MapObjectives.java:800), precomputed.'),
    }
    method_outputs = {
        'text': a('String', FORMULA, 'The fetched text (MapObjectives.java:798-800): the resolved string with UI.formatIcons applied, or "" for null input.')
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
        ('N2658', OWNER, 'source_map_objectives_objective_marker_fetch_text_state', JAVA_FILE, 'mindustry.game.MapObjectives.ObjectiveMarker', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed MapObjectives.ObjectiveMarker.fetchText(String) state from MapObjectives.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed MapObjectives.ObjectiveMarker.fetchText(String) state from MapObjectives.java.'))
        all_names.extend(names)

    # The N2658 ledger entry is shared by the six bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2658', {})
    source_symbols.upsert_source_slice(GODOT, 'N2658', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.game.MapObjectives.ObjectiveMarker'),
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
