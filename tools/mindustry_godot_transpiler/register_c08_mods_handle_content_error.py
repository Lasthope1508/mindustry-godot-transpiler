"""Mods.handleContentError(Content, Throwable) register (N2708, bundled).

Mods.handleContentError(Content, Throwable) is one of the six bundled mod error handling methods of N2708 (batch C8-46, C8-34 SLOT-B2, Tier B, canonical-only).
Frame (draft C8-34 SLOT-B2): Pure delegate: GD preloads SourceContentParserState and calls the sibling mark_error_content function; the parser field itself is not modeled.

NOT a twin-register: java_method `Mods.handleContentError(Content, Throwable)` is 0-hit in the ledger and the distinctive body lines are 0-hit in ledger exact_exprs (main-thread FREE-check plus body-literal check at HEAD 59d065d2). One slice source for the method itself: core/src/mindustry/mod/Mods.java.

Bundled-slice note: this script registers ONLY Mods.handleContentError(Content, Throwable). The other five methods of N2708 (ContentParser.markError(Content, LoadedMod, Fi, Throwable), ContentParser.markError(Content, Throwable), ContentParser.makeError(Throwable, Fi), ContentParser.getString(JsonValue, String), ContentParser.getType(JsonValue)) have their own register scripts and merge into the SAME N2708 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N1999 precedent); the merge is idempotent and order preserving, so the scripts run in draft order. Canonical-only: java_source core/src/mindustry/mod/Mods.java has no /type/, so no type mirror contract.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/Mods.java'
JAVA_CLASS = 'mindustry.mod.Mods'
PROOF = '/root/C08ModsHandleContentErrorProof'
OWNER = 'SourceModsState.source_mods_handle_content_error_state'
PREFIX = 'source_mods_handle_content_error'
TESTS = ['test_c08_mods_handle_content_error_registration', 'test_all_c08_mods_handle_content_error_input_evidence_is_exact', 'test_mods_handle_content_error_state', 'test_reference_graph_and_actual_c08_mods_handle_content_error']
SLICE_SOURCES = ['core/src/mindustry/mod/Mods.java']
EXACT_EXPRS = ['    public void handleContentError(Content content, Throwable error){', '        parser.markError(content, error);']
JAVA_METHOD = 'Mods.handleContentError(Content, Throwable)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Mods.handleContentError(Content, Throwable) Windows Godot proof -- debt in GOAL.md section 5: the N2708 proof runs headless on Linux here and waits for a Windows Godot run.', 'Mods.handleContentError(Content, Throwable) is CLEAN, verified at HEAD 59d065d2: java_method is 0-hit in the ledger (whitespace-normalized), the distinctive body lines are 0-hit in ledger exact_exprs, and the registry has 0 `source_mods_handle_content_error` symbols before this slice. No twin-register needed.', 'Frame (C8-34 SLOT-B2): Pure delegate: GD preloads SourceContentParserState and calls the sibling mark_error_content function; the parser field itself is not modeled. GD returns descriptors in the Dictionary envelope and never mutates frame inputs; Log/Strings/JsonValue callees are descriptor/precomputed frame values, never invoked.', 'The other five methods of the N2708 bundle (ContentParser.markError(Content, LoadedMod, Fi, Throwable), ContentParser.markError(Content, Throwable), ContentParser.makeError(Throwable, Fi), ContentParser.getString(JsonValue, String), ContentParser.getType(JsonValue)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Mods.handleContentError(Content, Throwable).', 'Canonical-only bundle: java_source is mod/ContentParser.java and mod/Mods.java (no /type/), so no type mirror contract is created for N2708.']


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
        'content': a('Dictionary', '    public void handleContentError(Content content, Throwable error){', 'Content descriptor {token, minfo} passed through to parser.markError.'),
        'error': a('Dictionary', '        parser.markError(content, error);', 'Throwable descriptor {simple_name, message, is_json_parse, is_npe, causes [[simple_name, message]...], neat_error}; causes/neat_error precomputed frame-side (Strings.getCauses/neatError not ported).'),
    }
    method_outputs = {
        'marked': a('bool', '        parser.markError(content, error);', 'Marked flag from the delegated ContentParser.markError(Content, Throwable).'),
        'dispatch': a('Variant', '        parser.markError(content, error);', 'Delegated Log dispatch, or null on no-op.'),
        'log_message': a('Variant', '        parser.markError(content, error);', 'Delegated Log.err message, or null on no-op.'),
        'minfo': a('Variant', '        parser.markError(content, error);', 'Mutated minfo copy when marked, else untouched minfo.'),
        'errored_content': a('Variant', '        parser.markError(content, error);', 'Updated erroredContent list when marked with a mod, else null.'),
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
