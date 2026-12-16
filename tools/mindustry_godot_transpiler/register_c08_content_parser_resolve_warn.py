"""ContentParser.resolve(String, Class<T>, boolean) register (N2807, bundled).

ContentParser.resolve(String, Class<T>, boolean) (core/src/mindustry/mod/ContentParser.java) is one of the six bundled methods of N2807 (batch C8-66, research C8-39 SLOT-B12, Tier B, CANONICAL-ONLY).
Frame confirmed by main thread at numbering 2026-12-16 (descriptor JsonValue/class-map precedent N2788/N2789): JsonValue fields, class map and nested callee results precomputed; GD preserves Java branch order, defaults and exact throw/warn messages.

NOT a twin-register: java_method is 0-hit in the ledger (exact, shorthand and raw forms, overload-aware) and every distinctive decl/body line is 0-hit in ledger exact_exprs. No twin-register needed.
One slice source for the method itself: core/src/mindustry/mod/ContentParser.java.

Bundled-slice note: this script registers ONLY ContentParser.resolve(String, Class<T>, boolean). The other five methods of N2807 have their own register scripts and merge into the SAME N2807 ledger entry; scripts run in draft order. CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/ContentParser.java'
PROOF = '/root/C08ContentParserResolveWarnProof'
OWNER = 'SourceContentParserState.source_content_parser_resolve_warn_state'
TESTS = ['test_c08_content_parser_resolve_warn_registration', 'test_all_c08_content_parser_resolve_warn_input_evidence_is_exact', 'test_content_parser_resolve_warn_state', 'test_reference_graph_and_actual_c08_content_parser_resolve_warn']
SLICE_SOURCES = ['core/src/mindustry/mod/ContentParser.java']
EXACT_EXPRS = ['public class ContentParser{', '    <T> Class<T> resolve(String base, Class<T> def, boolean warn){', '        //no base class specified', '        if((base == null || base.isEmpty()) && def != null) return def;', '', '        //return mapped class if found in the global map', '        var out = ClassMap.classes.get(!base.isEmpty() && Character.isLowerCase(base.charAt(0)) ? Strings.capitalize(base) : base);', '        if(out != null) return (Class<T>)out;', '        //try to resolve it as a raw class name', "        if(base.indexOf('.') != -1 && allowClassResolution){", '            try{', '                return (Class<T>)Class.forName(base);', '            }catch(Exception ignored){', '                //try to use mod class loader', '                try{', '                    return (Class<T>)Class.forName(base, true, mods.mainLoader());', '                }catch(Exception ignore){}', '            }', '        }', '', '        if(def != null){', '            if(warn) warn("[@] No type \'" + base + "\' found, defaulting to type \'" + def.getSimpleName() + "\'", currentFile != null ? currentFile : currentMod != null ? currentMod.name : "");', '            return def;', '        }', '        throw new IllegalArgumentException("Type not found: " + base);', '    }']
JAVA_METHOD = 'ContentParser.resolve(String, Class<T>, boolean)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['ContentParser.resolve(String, Class<T>, boolean) Windows Godot proof -- debt in GOAL.md section 5: the N2807 proof runs headless on Linux here and waits for a Windows Godot run.', 'ContentParser.resolve(String, Class<T>, boolean) is CLEAN, verified at HEAD 5e7d3970: java_method is 0-hit in the ledger (exact, shorthand and raw forms, overload-aware; ContentParser.resolve(String) of N2775 is a different overload) and every distinctive decl/body line is 0-hit in ledger exact_exprs. No twin-register needed.', 'Frame confirmed by main thread at numbering 2026-12-16 (descriptor JsonValue/class-map precedent N2788/N2789): JsonValue fields, class map and nested callee results precomputed; GD preserves Java branch order, defaults and exact throw/warn messages.', 'The other methods of the N2807 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY ContentParser.resolve(String, Class<T>, boolean).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2807.']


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
        'base': a('Variant', '    <T> Class<T> resolve(String base, Class<T> def, boolean warn){', 'Base type name verbatim, may be null.'),
        'def': a('Variant', '        if((base == null || base.isEmpty()) && def != null) return def;', 'Default class simple-name descriptor, null when absent.'),
        'warn': a('bool', '            if(warn) warn("[@] No type \'" + base + "\' found, defaulting to type \'" + def.getSimpleName() + "\'", currentFile != null ? currentFile : currentMod != null ? currentMod.name : "");', 'Whether the defaulting warn fires.'),
        'classes': a('Dictionary', '        var out = ClassMap.classes.get(!base.isEmpty() && Character.isLowerCase(base.charAt(0)) ? Strings.capitalize(base) : base);', 'Precomputed ClassMap.classes lookup by key.'),
        'allow_class_resolution': a('bool', "        if(base.indexOf('.') != -1 && allowClassResolution){", 'Whether dotted names may load raw classes.'),
        'for_name': a('Dictionary', '                return (Class<T>)Class.forName(base);', 'Precomputed Class.forName successes by name.'),
        'main_loader_for_name': a('Dictionary', '                    return (Class<T>)Class.forName(base, true, mods.mainLoader());', 'Precomputed mod-loader Class.forName successes by name.'),
        'current_file': a('Variant', '            if(warn) warn("[@] No type \'" + base + "\' found, defaulting to type \'" + def.getSimpleName() + "\'", currentFile != null ? currentFile : currentMod != null ? currentMod.name : "");', 'Current file token for the warn context, null when unset.'),
        'current_mod_name': a('Variant', '            if(warn) warn("[@] No type \'" + base + "\' found, defaulting to type \'" + def.getSimpleName() + "\'", currentFile != null ? currentFile : currentMod != null ? currentMod.name : "");', 'Current mod name for the warn context, null when unset.'),
    }
    method_outputs = {
        'resolved': a('Variant', '        if(out != null) return (Class<T>)out;', 'Resolved class descriptor or default, null on throw.'),
        'throws': a('bool', '        throw new IllegalArgumentException("Type not found: " + base);', 'True when Java throws.'),
        'error_message': a('Variant', '        throw new IllegalArgumentException("Type not found: " + base);', 'Exact Java message, null on success.'),
        'key': a('Variant', '        var out = ClassMap.classes.get(!base.isEmpty() && Character.isLowerCase(base.charAt(0)) ? Strings.capitalize(base) : base);', 'Class-map key after the lowercase capitalize rule, null on the early default return.'),
        'ops': a('Array', '        var out = ClassMap.classes.get(!base.isEmpty() && Character.isLowerCase(base.charAt(0)) ? Strings.capitalize(base) : base);', 'Descriptor ops in Java order, warn last.'),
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
        ('N2807', OWNER, 'source_content_parser_resolve_warn_state', JAVA_FILE, 'mindustry.mod.ContentParser', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ContentParser.resolve(String, Class<T>, boolean) state from ContentParser.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ContentParser.resolve(String, Class<T>, boolean) state from ContentParser.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2807', {})
    source_symbols.upsert_source_slice(GODOT, 'N2807', dict(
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
