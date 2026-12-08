"""Register UI.getIcon(String, String) (N2613, bundled).

UI.getIcon(String, String) (UI.java:283-284) is one of the
eleven bundled methods of N2613 (batch C8-27
SLOT-A3, Tier A: mixed singles x11):
    public TextureRegionDrawable getIcon(String name, String def){
        if(Icon.icons.containsKey(name)) return Icon.icons.get(name);
        return getIcon(def);
on `public class UI implements ApplicationListener, Loadable{` (UI.java:36).
Frame: drawables are represented by name -- the frame supplies the Icon.icons membership test, the icon drawable name and the getIcon(def) fallback result, all precomputed; the GD function is a pure branch. The GD symbol carries the _string suffix for the second String parameter (the bundle naming convention).
GD home: SourceUIState.gd (NEW in this bundle by UI.getIcon(String)); the two-arg overload follows the one-arg in Java order (283 after 278).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD 3ac5172f (2026-12-08,
ledger 2066, registry 13257) that the
java_method is 0-hit in the ledger
(whitespace-normalized), the decl+return pair
is 0-hit in every slice's exact_exprs, the
registry has no sibling symbol for this
method and the GD symbol is 0-hit before this
slice.

Bundled-slice note: this script registers ONLY
UI.getIcon(String, String). The other ten methods of
the bundle have their own register scripts and
merge into the SAME N2613 ledger entry
(combined java_method / godot_owner /
runtime_proof joined with "; ", the
N1800/N2585 precedent); the merge is idempotent
and order preserving, so the scripts run in
bundle order and any single run leaves the
entry coherent.

Mirror note: the N2613 bundle's joined
java_source contains "/type/" (Planet.java
lives in mindustry/type/), so the bundle also
carries ONE merged contract keyed by the
joined godot_owner in the canonical
source_api_contracts.json, mirrored into
source_modules/type_api_contracts.json with
canonical_contract pointing at it, and the
slice entry appears in
source_modules/type_slices.json (both shards
are rebuilt from the canonical files by the
register-script tail loop).
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/UI.java'
PROOF = '/root/C08UIGetIconStringProof'
OWNER = 'SourceUIState.source_ui_get_icon_string_state'
TESTS = ['test_c08_ui_get_icon_string_registration', 'test_all_c08_ui_get_icon_string_input_evidence_is_exact', 'test_ui_get_icon_string_state', 'test_reference_graph_and_actual_c08_ui_get_icon_string']
# The slice sources the N2613 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = ['core/src/mindustry/core/UI.java']
DECL = '    public TextureRegionDrawable getIcon(String name, String def){'
FORMULA = '        return getIcon(def);'
EXACT_EXPRS = [
    '    public TextureRegionDrawable getIcon(String name, String def){',
    '        if(Icon.icons.containsKey(name)) return Icon.icons.get(name);',
    '        return getIcon(def);',
    'public class UI implements ApplicationListener, Loadable{',
]
JAVA_METHOD = 'UI.getIcon(String, String)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'UI.getIcon(String, String) Windows Godot proof -- debt in GOAL.md section 5: the N2613 proof runs headless on Linux here and waits for a Windows Godot run.',
    'UI.getIcon(String, String) is CLEAN, verified by the main thread (2026-12-08, HEAD 3ac5172f): java_method 0-hit (whitespace-normalized), the decl+return pair 0-hit in ledger exact_exprs, the registry has no sibling symbol and the GD symbol is 0-hit. No twin-register needed. The closing `    }` and the class line in EXACT_EXPRS are generic literals shared by many slices -- not twins (the pair decides, the N2493 precedent).',
    'Frame (C8-27 SLOT-A3): the fallback is the getIcon(def) result precomputed by the frame (getIcon(String) is ported in this same bundle); no live atlas or Icon map is touched.',
    'Bundled-slice note: this script registers ONLY UI.getIcon(String, String). The other ten methods of the N2613 bundle have their own register scripts and merge into the SAME N2613 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'This overload does NOT fall back to the atlas "error" drawable directly -- it recurses into getIcon(def), whose own fallback is the atlas drawable. The two getIcon bodies share the membership line; the decl+return pairs are distinct, so neither is a twin of the other.',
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
        'name': a('String', FORMULA, 'The icon name argument (UI.java:283): the key tested against the Icon.icons map.'),
        'def': a('String', FORMULA, 'The default icon name argument (UI.java:283): the name the fallback getIcon(def) call resolves when the icon is absent.'),
        'icon_present': a('bool', FORMULA, 'Whether Icon.icons contains the name (UI.java:284): the frame resolved the map membership.'),
        'icon': a('String', FORMULA, 'The Icon.icons drawable for the name the frame resolved (UI.java:284), as a drawable name: returned when present.'),
        'fallback_icon': a('String', FORMULA, 'The getIcon(def) result the frame resolved (UI.java:284), as a drawable name: the fallback when the icon is absent; getIcon(String) itself is ported in this same bundle.'),
    }
    method_outputs = {
        'icon': a('String', FORMULA, 'The resolved icon drawable name (UI.java:284): the Icon.icons entry when present, else the getIcon(def) fallback.'),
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
        ('N2613', OWNER, 'source_ui_get_icon_string_state', JAVA_FILE, 'mindustry.core.UI', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed UI.getIcon(String, String) state from UI.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed UI.getIcon(String, String) state from UI.java.'))
        all_names.extend(names)

    # The N2613 ledger entry is shared by the eleven bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2613', {})
    source_symbols.upsert_source_slice(GODOT, 'N2613', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.core.UI'),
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
