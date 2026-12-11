"""ContentParser.markError(Content, LoadedMod, Fi, Throwable) register (N2708, bundled).

ContentParser.markError(Content, LoadedMod, Fi, Throwable) is one of the six bundled mod error handling methods of N2708 (batch C8-46, C8-34 SLOT-B2, Tier B, canonical-only).
Frame (draft C8-34 SLOT-B2): Log descriptor not invoked; minfo dict mutated on a copy, error text from the sibling make_error GD function, erroredContent appends the content token only when mod is non-null.

NOT a twin-register: java_method `ContentParser.markError(Content, LoadedMod, Fi, Throwable)` is 0-hit in the ledger and the distinctive body lines are 0-hit in ledger exact_exprs (main-thread FREE-check plus body-literal check at HEAD 59d065d2). One slice source for the method itself: core/src/mindustry/mod/ContentParser.java.

Bundled-slice note: this script registers ONLY ContentParser.markError(Content, LoadedMod, Fi, Throwable). The other five methods of N2708 (ContentParser.markError(Content, Throwable), Mods.handleContentError(Content, Throwable), ContentParser.makeError(Throwable, Fi), ContentParser.getString(JsonValue, String), ContentParser.getType(JsonValue)) have their own register scripts and merge into the SAME N2708 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N1999 precedent); the merge is idempotent and order preserving, so the scripts run in draft order. Canonical-only: java_source core/src/mindustry/mod/ContentParser.java has no /type/, so no type mirror contract.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/ContentParser.java'
JAVA_CLASS = 'mindustry.mod.ContentParser'
PROOF = '/root/C08ContentParserMarkErrorProof'
OWNER = 'SourceContentParserState.source_content_parser_mark_error_state'
PREFIX = 'source_content_parser_mark_error'
TESTS = ['test_c08_content_parser_mark_error_registration', 'test_all_c08_content_parser_mark_error_input_evidence_is_exact', 'test_content_parser_mark_error_state', 'test_reference_graph_and_actual_c08_content_parser_mark_error']
SLICE_SOURCES = ['core/src/mindustry/mod/ContentParser.java']
EXACT_EXPRS = ['    public void markError(Content content, LoadedMod mod, Fi file, Throwable error){', '        Log.err("Error loading content: " + file, error);', '        content.minfo.mod = mod;', '        content.minfo.sourceFile = file;', '        content.minfo.error = makeError(error, file);', '        content.minfo.baseError = error;', '        if(mod != null){', '            mod.erroredContent.add(content);']
JAVA_METHOD = 'ContentParser.markError(Content, LoadedMod, Fi, Throwable)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['ContentParser.markError(Content, LoadedMod, Fi, Throwable) Windows Godot proof -- debt in GOAL.md section 5: the N2708 proof runs headless on Linux here and waits for a Windows Godot run.', 'ContentParser.markError(Content, LoadedMod, Fi, Throwable) is CLEAN, verified at HEAD 59d065d2: java_method is 0-hit in the ledger (whitespace-normalized), the distinctive body lines are 0-hit in ledger exact_exprs, and the registry has 0 `source_content_parser_mark_error` symbols before this slice. No twin-register needed.', 'Frame (C8-34 SLOT-B2): Log descriptor not invoked; minfo dict mutated on a copy, error text from the sibling make_error GD function, erroredContent appends the content token only when mod is non-null. GD returns descriptors in the Dictionary envelope and never mutates frame inputs; Log/Strings/JsonValue callees are descriptor/precomputed frame values, never invoked.', 'The other five methods of the N2708 bundle (ContentParser.markError(Content, Throwable), Mods.handleContentError(Content, Throwable), ContentParser.makeError(Throwable, Fi), ContentParser.getString(JsonValue, String), ContentParser.getType(JsonValue)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY ContentParser.markError(Content, LoadedMod, Fi, Throwable).', 'Canonical-only bundle: java_source is mod/ContentParser.java and mod/Mods.java (no /type/), so no type mirror contract is created for N2708.']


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
        'content': a('Dictionary', '    public void markError(Content content, LoadedMod mod, Fi file, Throwable error){', 'Content descriptor {token, minfo}; token is appended to errored_content.'),
        'mod': a('Variant', '        if(mod != null){', 'LoadedMod descriptor {name, errored_content} or null.'),
        'file': a('Dictionary', '        content.minfo.sourceFile = file;', 'Fi descriptor {name, path}; path is the Fi toString for Log.err, name feeds makeError.'),
        'error': a('Dictionary', '        content.minfo.baseError = error;', 'Throwable descriptor {simple_name, message, is_json_parse, is_npe, causes [[simple_name, message]...], neat_error}; causes/neat_error precomputed frame-side (Strings.getCauses/neatError not ported).'),
    }
    method_outputs = {
        'marked': a('bool', '        content.minfo.error = makeError(error, file);', 'True: the 4-arg body always marks.'),
        'dispatch': a('String', '        Log.err("Error loading content: " + file, error);', 'Log descriptor dispatch name; nothing is logged.'),
        'log_message': a('String', '        Log.err("Error loading content: " + file, error);', 'Log.err message with the Fi path appended.'),
        'minfo': a('Dictionary', '        content.minfo.mod = mod;', 'Mutated ModContentInfo copy {mod, source_file, error, base_error}.'),
        'errored_content': a('Variant', '            mod.erroredContent.add(content);', 'Updated erroredContent token list, or null when mod is null.'),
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
        ('N2708', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2708', {})
    source_symbols.upsert_source_slice(GODOT, 'N2708', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), JAVA_CLASS),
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
