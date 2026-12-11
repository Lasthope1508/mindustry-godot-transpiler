"""ContentParser.makeError(Throwable, Fi) register (N2708, bundled).

ContentParser.makeError(Throwable, Fi) is one of the six bundled mod error handling methods of N2708 (batch C8-46, C8-34 SLOT-B2, Tier B, canonical-only).
Frame (draft C8-34 SLOT-B2): Causes list [simpleName, message] and neat_error precomputed; GD strips every Exception from simple names and every mindustry./arc. from cause messages, branch order JsonParse (message non-null) then NPE then causes.

NOT a twin-register: java_method `ContentParser.makeError(Throwable, Fi)` is 0-hit in the ledger and the distinctive body lines are 0-hit in ledger exact_exprs (main-thread FREE-check plus body-literal check at HEAD 59d065d2). One slice source for the method itself: core/src/mindustry/mod/ContentParser.java.

Bundled-slice note: this script registers ONLY ContentParser.makeError(Throwable, Fi). The other five methods of N2708 (ContentParser.markError(Content, LoadedMod, Fi, Throwable), ContentParser.markError(Content, Throwable), Mods.handleContentError(Content, Throwable), ContentParser.getString(JsonValue, String), ContentParser.getType(JsonValue)) have their own register scripts and merge into the SAME N2708 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N1999 precedent); the merge is idempotent and order preserving, so the scripts run in draft order. Canonical-only: java_source core/src/mindustry/mod/ContentParser.java has no /type/, so no type mirror contract.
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
PROOF = '/root/C08ContentParserMakeErrorProof'
OWNER = 'SourceContentParserState.source_content_parser_make_error_state'
PREFIX = 'source_content_parser_make_error'
TESTS = ['test_c08_content_parser_make_error_registration', 'test_all_c08_content_parser_make_error_input_evidence_is_exact', 'test_content_parser_make_error_state', 'test_reference_graph_and_actual_c08_content_parser_make_error']
SLICE_SOURCES = ['core/src/mindustry/mod/ContentParser.java']
EXACT_EXPRS = ['    private String makeError(Throwable t, Fi file){', '        StringBuilder builder = new StringBuilder();', '        builder.append("[lightgray]").append("File: ").append(file.name()).append("[]\\n\\n");', '        if(t.getMessage() != null && t instanceof JsonParseException){', '            builder.append("[accent][[JsonParse][] ").append(":\\n").append(t.getMessage());', '        }else if(t instanceof NullPointerException){', '            builder.append(Strings.neatError(t));', '            Seq<Throwable> causes = Strings.getCauses(t);', '                builder.append("[accent][[").append(e.getClass().getSimpleName().replace("Exception", ""))', '                e.getMessage().replace("mindustry.", "").replace("arc.", "") : "").append("\\n");', '        return builder.toString();']
JAVA_METHOD = 'ContentParser.makeError(Throwable, Fi)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['ContentParser.makeError(Throwable, Fi) Windows Godot proof -- debt in GOAL.md section 5: the N2708 proof runs headless on Linux here and waits for a Windows Godot run.', 'ContentParser.makeError(Throwable, Fi) is CLEAN, verified at HEAD 59d065d2: java_method is 0-hit in the ledger (whitespace-normalized), the distinctive body lines are 0-hit in ledger exact_exprs, and the registry has 0 `source_content_parser_make_error` symbols before this slice. No twin-register needed.', 'Frame (C8-34 SLOT-B2): Causes list [simpleName, message] and neat_error precomputed; GD strips every Exception from simple names and every mindustry./arc. from cause messages, branch order JsonParse (message non-null) then NPE then causes. GD returns descriptors in the Dictionary envelope and never mutates frame inputs; Log/Strings/JsonValue callees are descriptor/precomputed frame values, never invoked.', 'The other five methods of the N2708 bundle (ContentParser.markError(Content, LoadedMod, Fi, Throwable), ContentParser.markError(Content, Throwable), Mods.handleContentError(Content, Throwable), ContentParser.getString(JsonValue, String), ContentParser.getType(JsonValue)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY ContentParser.makeError(Throwable, Fi).', 'Canonical-only bundle: java_source is mod/ContentParser.java and mod/Mods.java (no /type/), so no type mirror contract is created for N2708.']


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
        'error': a('Dictionary', '    private String makeError(Throwable t, Fi file){', 'Throwable descriptor {simple_name, message, is_json_parse, is_npe, causes [[simple_name, message]...], neat_error}; causes/neat_error precomputed frame-side (Strings.getCauses/neatError not ported).'),
        'file_name': a('String', '        builder.append("[lightgray]").append("File: ").append(file.name()).append("[]\\n\\n");', 'Precomputed Fi.name() of the source file.'),
    }
    method_outputs = {
        'error_text': a('String', '        return builder.toString();', 'Formatted error text: header plus JsonParse/neatError/causes branch.'),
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
