"""ContentParser.readBundle(ContentType, String, JsonValue) register (N2788, bundled).

ContentParser.readBundle(ContentType, String, JsonValue) (core/src/mindustry/mod/ContentParser.java) is one of the six bundled methods of N2788 (batch C8-62, research C8-38 SLOT-B11, Tier B, CANONICAL-ONLY).
Frame confirmed by main thread at numbering 2026-12-15 (descriptor precedent): locate/bundle-has/bundle-depth precomputed; GD builds entry name, puts name/description only when bundle lacks key, always removes value keys, input unmutated.

NOT a twin-register: java_method is 0-hit in the ledger (exact, shorthand and raw forms, overload-aware) and every distinctive decl/body line is 0-hit in ledger exact_exprs. No twin-register needed.
One slice source for the method itself: core/src/mindustry/mod/ContentParser.java.

Bundled-slice note: this script registers ONLY ContentParser.readBundle(ContentType, String, JsonValue). The other five methods of N2788 have their own register scripts and merge into the SAME N2788 ledger entry; scripts run in draft order. CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/ContentParser.java'
PROOF = '/root/C08ContentParserReadBundleProof'
OWNER = 'SourceContentParserState.source_content_parser_read_bundle_state'
TESTS = ['test_c08_content_parser_read_bundle_registration', 'test_all_c08_content_parser_read_bundle_input_evidence_is_exact', 'test_content_parser_read_bundle_state', 'test_reference_graph_and_actual_c08_content_parser_read_bundle']
SLICE_SOURCES = ['core/src/mindustry/mod/ContentParser.java']
EXACT_EXPRS = ['public class ContentParser{', '    private void readBundle(ContentType type, String name, JsonValue value){', '        UnlockableContent cont = allowPatching && locate(type, name) instanceof UnlockableContent ? locate(type, name) : null;', '        String entryName = cont == null ? type + "." + currentMod.name + "-" + name + "." : type + "." + cont.name + ".";', '        I18NBundle bundle = Core.bundle;', '        while(bundle.getParent() != null) bundle = bundle.getParent();', '        if(value.has("name")){', '            if(!Core.bundle.has(entryName + "name")){', '                bundle.getProperties().put(entryName + "name", value.getString("name"));', '                if(cont != null) cont.localizedName = value.getString("name");', '            }', '            value.remove("name");', '        }', '        if(value.has("description")){', '            if(!Core.bundle.has(entryName + "description")){', '                bundle.getProperties().put(entryName + "description", value.getString("description"));', '                if(cont != null) cont.description = value.getString("description");', '            }', '            value.remove("description");', '        }', '    }']
JAVA_METHOD = 'ContentParser.readBundle(ContentType, String, JsonValue)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['ContentParser.readBundle(ContentType, String, JsonValue) Windows Godot proof -- debt in GOAL.md section 5: the N2788 proof runs headless on Linux here and waits for a Windows Godot run.', 'ContentParser.readBundle(ContentType, String, JsonValue) is CLEAN, verified at HEAD 7e93a28d: java_method is 0-hit in the ledger (exact, shorthand and raw forms, overload-aware) and every distinctive decl/body line is 0-hit in ledger exact_exprs; shared generic lines are decl-share only. No twin-register needed.', 'Frame confirmed by main thread at numbering 2026-12-15 (descriptor precedent): locate/bundle-has/bundle-depth precomputed; GD builds entry name, puts name/description only when bundle lacks key, always removes value keys, input unmutated.', 'The other methods of the N2788 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY ContentParser.readBundle(ContentType, String, JsonValue).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2788.']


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
        'type_name': a('String', '    private void readBundle(ContentType type, String name, JsonValue value){', 'ContentType name prefixing the bundle entry name.'),
        'name': a('String', '    private void readBundle(ContentType type, String name, JsonValue value){', 'Content name in the entry name.'),
        'value': a('Dictionary', '    private void readBundle(ContentType type, String name, JsonValue value){', 'JsonValue child dict frame, never mutated.'),
        'allow_patching': a('bool', '        UnlockableContent cont = allowPatching && locate(type, name) instanceof UnlockableContent ? locate(type, name) : null;', 'Whether patching is allowed (gates the located content).'),
        'located': a('Variant', '        UnlockableContent cont = allowPatching && locate(type, name) instanceof UnlockableContent ? locate(type, name) : null;', 'Precomputed locate(type, name) descriptor with is_unlockable flag, null allowed.'),
        'current_mod_name': a('String', '        String entryName = cont == null ? type + "." + currentMod.name + "-" + name + "." : type + "." + cont.name + ".";', 'currentMod.name for the non-patching entry name.'),
        'bundle_has': a('Dictionary', '            if(!Core.bundle.has(entryName + "name")){', 'Precomputed Core.bundle.has(entryName + key) flags for name/description.'),
        'bundle_depth': a('int', '        while(bundle.getParent() != null) bundle = bundle.getParent();', 'Precomputed bundle parent-chain depth walked to the root bundle.'),
    }
    method_outputs = {
        'entry_name': a('String', '        String entryName = cont == null ? type + "." + currentMod.name + "-" + name + "." : type + "." + cont.name + ".";', 'Bundle entry name built in GD.'),
        'properties': a('Dictionary', '                bundle.getProperties().put(entryName + "name", value.getString("name"));', 'Root bundle properties put by this call.'),
        'localized_name': a('Variant', '                if(cont != null) cont.localizedName = value.getString("name");', 'cont.localizedName set only on put, else null.'),
        'description': a('Variant', '                bundle.getProperties().put(entryName + "description", value.getString("description"));', 'cont.description set only on put, else null.'),
        'value': a('Dictionary', '            value.remove("name");', 'Value dict with name/description removed.'),
        'bundle_hops': a('int', '        while(bundle.getParent() != null) bundle = bundle.getParent();', 'Parent hops to the root bundle.'),
    }
    return method_inputs, method_outputs


def verify():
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
        ('N2788', OWNER, 'source_content_parser_read_bundle_state', JAVA_FILE, 'mindustry.mod.ContentParser', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ContentParser.readBundle(ContentType, String, JsonValue) state from ContentParser.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ContentParser.readBundle(ContentType, String, JsonValue) state from ContentParser.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2788', {})
    source_symbols.upsert_source_slice(GODOT, 'N2788', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.mod.ContentParser'),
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
