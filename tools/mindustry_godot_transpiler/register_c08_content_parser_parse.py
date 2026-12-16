"""ContentParser.parse(LoadedMod,String,String,Fi,ContentType) register (N2822, bundled).

ContentParser.parse(LoadedMod,String,String,Fi,ContentType) (core/src/mindustry/mod/ContentParser.java:1024-1054) is one of the five bundled methods of N2822 (batch C8-69, research C8-40 SLOT-B5, Tier B, CANONICAL-ONLY).
Frame confirmed by main thread at numbering 2026-12-17 (descriptor JsonValue/class-map, precedent B12 C8-39): descriptor/callee-result only, no F1-F6 body (in particular no F2 JsonIO-string body), no twin-register.
fromJson/Jval and TypeParser bodies are callee-result descriptors; checkInit/locate bodies already ported as sibling slices.

NOT a twin-register: CLEAN verified at HEAD 38aed73e: java_method prefix 0-hit in the ledger (exact, shorthand and raw forms, overload-aware), distinctive decl/body literals 0-hit in ledger exact_exprs, registry stem and GD symbol 0-hit, N2822 free. No twin-register needed.
One slice source for the method itself: core/src/mindustry/mod/ContentParser.java.

Bundled-slice note: this script registers ONLY ContentParser.parse(LoadedMod,String,String,Fi,ContentType). The other four methods of N2822 have their own register scripts and merge into the SAME N2822 ledger entry; scripts run in Java order. CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/ContentParser.java'
PROOF = '/root/C08ContentParserParseProof'
OWNER = 'SourceContentParserState.source_content_parser_parse_state'
TESTS = ['test_c08_content_parser_parse_registration', 'test_all_c08_content_parser_parse_input_evidence_is_exact', 'test_content_parser_parse_state', 'test_reference_graph_and_actual_c08_content_parser_parse']
SLICE_SOURCES = ['core/src/mindustry/mod/ContentParser.java']
EXACT_EXPRS = ['    public Content parse(LoadedMod mod, String name, String json, Fi file, ContentType type) throws Exception{', '        checkInit();', '        if(file.extension().equals("json")){', '            json = json.replace("#", "\\\\#");', '        currentFile = file;', '        currentMod = mod;', '        var rawValue = parser.fromJson(null, Jval.read(json).toString(Jformat.plain));', '        if(!(rawValue instanceof JsonValue value)) throw new SerializationException("Content JSON must be an object, not a single value.");', '        if(!parsers.containsKey(type)){', '            throw new SerializationException("No parsers for content type \'" + type + "\'");', '        boolean located = allowPatching && locate(type, name) != null;', '        Content c = parsers.get(type).parse(mod.name, name, value);', '        c.minfo.sourceFile = file;', '        toBeParsed.add(c);', '        if(!located){', '            c.minfo.mod = mod;', '        currentMod = null;', '        currentFile = null;', '        return c;']
JAVA_METHOD = 'ContentParser.parse(LoadedMod,String,String,Fi,ContentType)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['ContentParser.parse(LoadedMod,String,String,Fi,ContentType) Windows Godot proof -- debt in GOAL.md section 5: the N2822 proof runs headless on Linux here and waits for a Windows Godot run.', 'ContentParser.parse(LoadedMod,String,String,Fi,ContentType) is CLEAN, verified at HEAD 38aed73e: java_method prefix 0-hit in the ledger (exact, shorthand and raw forms, overload-aware), distinctive decl/body literals 0-hit in ledger exact_exprs, registry stem and GD symbol 0-hit, N2822 free. No twin-register needed.', 'Frame confirmed by main thread at numbering 2026-12-17 (descriptor JsonValue/class-map, precedent B12 C8-39): descriptor/callee-result only, no F1-F6 body (in particular no F2 JsonIO-string body), no twin-register.', 'fromJson/Jval and TypeParser bodies are callee-result descriptors; checkInit/locate bodies already ported as sibling slices.', 'The other methods of the N2822 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY ContentParser.parse(LoadedMod,String,String,Fi,ContentType).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2822.']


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
        'mod_name': a('String', '    public Content parse(LoadedMod mod, String name, String json, Fi file, ContentType type) throws Exception{', 'LoadedMod name (mod.name).'),
        'name': a('String', '    public Content parse(LoadedMod mod, String name, String json, Fi file, ContentType type) throws Exception{', 'Content name without extension.'),
        'json': a('String', '    public Content parse(LoadedMod mod, String name, String json, Fi file, ContentType type) throws Exception{', 'Raw json text.'),
        'file_name': a('String', '        currentFile = file;', 'Source Fi by name.'),
        'file_extension': a('String', '        if(file.extension().equals("json")){', 'file.extension() result.'),
        'type_name': a('String', '        if(!parsers.containsKey(type)){', 'ContentType by name.'),
        'raw_is_json_value': a('bool', '        if(!(rawValue instanceof JsonValue value)) throw new SerializationException("Content JSON must be an object, not a single value.");', 'rawValue instanceof JsonValue result.'),
        'parser_registered': a('bool', '        if(!parsers.containsKey(type)){', 'parsers.containsKey(type) result.'),
        'allow_patching': a('bool', '        boolean located = allowPatching && locate(type, name) != null;', 'allowPatching field value.'),
        'located_content': a('Variant', '        boolean located = allowPatching && locate(type, name) != null;', 'locate(type, name) result descriptor, callee-result, null allowed.'),
        'parsed_content': a('Variant', '        Content c = parsers.get(type).parse(mod.name, name, value);', 'TypeParser parse result descriptor, callee-result.'),
    }
    method_outputs = {
        'result': a('Variant', '        return c;', 'Parsed content descriptor, null on throw.'),
        'json_transformed': a('String', '            json = json.replace("#", "\\\\#");', 'Json after hash escaping, json extension only.'),
        'located': a('bool', '        boolean located = allowPatching && locate(type, name) != null;', 'allowPatching && locate non-null.'),
        'locate_checked': a('bool', '        boolean located = allowPatching && locate(type, name) != null;', 'Short-circuit pin: locate evaluated only when patching allowed.'),
        'throws': a('bool', '        if(!(rawValue instanceof JsonValue value)) throw new SerializationException("Content JSON must be an object, not a single value.");', 'True on either SerializationException.'),
        'error_message': a('Variant', '            throw new SerializationException("No parsers for content type \'" + type + "\'");', 'Exact SerializationException message built in GD, null on success.'),
        'minfo_mod_set': a('bool', '            c.minfo.mod = mod;', 'True only when not located.'),
        'current_mod_after': a('Variant', '        currentMod = null;', 'Mod name left set on throw, null on success.'),
        'current_file_after': a('Variant', '        currentFile = null;', 'File name left set on throw, null on success.'),
        'ops': a('Array', '        checkInit();', 'check_init through clear_current_file ops in Java order; partial on throw.'),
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
        ('N2822', OWNER, 'source_content_parser_parse_state', JAVA_FILE, 'mindustry.mod.ContentParser', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ContentParser.parse(LoadedMod,String,String,Fi,ContentType) state from ContentParser.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ContentParser.parse(LoadedMod,String,String,Fi,ContentType) state from ContentParser.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2822', {})
    source_symbols.upsert_source_slice(GODOT, 'N2822', dict(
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
