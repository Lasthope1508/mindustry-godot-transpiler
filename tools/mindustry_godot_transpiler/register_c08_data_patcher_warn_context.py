"""DataPatcher.warnContext(Content, Fi, String, Object...) register (N2709, bundled).

DataPatcher.warnContext(Content, Fi, String, Object...) is one of the six bundled DataPatcher registration/warn methods of N2709 (batch C8-46, C8-34 SLOT-B3, Tier B, canonical-only).
Frame (draft C8-34 SLOT-B3): State {currently_applying_patch, currently_applying_content} warning-list descriptors; current_content null or {minfo_asset}; fmt pre-stringified, GD runs Strings.format at-sign substitution; current_file accepted and unused as in Java; Log.warn descriptor fires on every route; inputs not mutated.

NOT a twin-register: java_method `DataPatcher.warnContext(Content, Fi, String, Object...)` is 0-hit in the ledger and the distinctive body lines are 0-hit in ledger exact_exprs (main-thread FREE-check plus body-literal check at HEAD 6d693423). One slice source for the method itself: core/src/mindustry/mod/DataPatcher.java.

Bundled-slice note: this script registers ONLY DataPatcher.warnContext(Content, Fi, String, Object...). The other five methods of N2709 (DataPatcher.createParser(), DataPatcher.visit(Object), DataPatcher.reset(Runnable), DataPatcher.warn(String, Object...), DataPatcher.after(Runnable)) have their own register scripts and merge into the SAME N2709 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N1999 precedent); the merge is idempotent and order preserving, so the scripts run in draft order. Canonical-only: java_source core/src/mindustry/mod/DataPatcher.java has no /type/, so no type mirror contract.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/DataPatcher.java'
JAVA_CLASS = 'mindustry.mod.DataPatcher'
PROOF = '/root/C08DataPatcherWarnContextProof'
OWNER = 'SourceDataPatcherState.source_data_patcher_warn_context_state'
PREFIX = 'source_data_patcher_warn_context'
TESTS = ['test_c08_data_patcher_warn_context_registration', 'test_all_c08_data_patcher_warn_context_input_evidence_is_exact', 'test_data_patcher_warn_context_state', 'test_reference_graph_and_actual_c08_data_patcher_warn_context']
SLICE_SOURCES = ['core/src/mindustry/mod/DataPatcher.java']
EXACT_EXPRS = ['    void warnContext(@Nullable Content currentContent, @Nullable Fi currentFile, String error, Object... fmt){', '        String formatted = Strings.format(error, fmt);', '        if(currentlyApplyingPatch != null){', '            currentlyApplyingPatch.warnings.add(formatted);', '        }else if(currentlyApplyingContent != null && (currentlyApplyingContent.content == null || currentlyApplyingContent.content.minfo.asset == null)){', '            currentlyApplyingContent.warnings.add(formatted);', '        }else if(currentContent != null && currentContent.minfo.asset != null){', '            currentContent.minfo.asset.warnings.add(formatted);', '        Log.warn("[ContentPatcher] " + formatted);']
JAVA_METHOD = 'DataPatcher.warnContext(Content, Fi, String, Object...)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['DataPatcher.warnContext(Content, Fi, String, Object...) Windows Godot proof -- debt in GOAL.md section 5: the N2709 proof runs headless on Linux here and waits for a Windows Godot run.', 'DataPatcher.warnContext(Content, Fi, String, Object...) is CLEAN, verified at HEAD 6d693423: java_method is 0-hit in the ledger (whitespace-normalized), the distinctive body lines are 0-hit in ledger exact_exprs, and the registry has 0 `source_data_patcher_warn_context` symbols before this slice. No twin-register needed.', 'Frame (C8-34 SLOT-B3): State {currently_applying_patch, currently_applying_content} warning-list descriptors; current_content null or {minfo_asset}; fmt pre-stringified, GD runs Strings.format at-sign substitution; current_file accepted and unused as in Java; Log.warn descriptor fires on every route; inputs not mutated. GD returns descriptors in the Dictionary envelope and never mutates frame inputs; Runnable/Log/ContentParser callees are descriptor/precomputed frame values, never invoked.', 'The other five methods of the N2709 bundle (DataPatcher.createParser(), DataPatcher.visit(Object), DataPatcher.reset(Runnable), DataPatcher.warn(String, Object...), DataPatcher.after(Runnable)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY DataPatcher.warnContext(Content, Fi, String, Object...).', 'Canonical-only bundle: java_source is mod/DataPatcher.java (no /type/), so no type mirror contract is created for N2709.']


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
        'state': a('Dictionary', '    void warnContext(@Nullable Content currentContent, @Nullable Fi currentFile, String error, Object... fmt){', 'Warn state {currently_applying_patch, currently_applying_content} of warning-list descriptors or null.'),
        'current_content': a('Variant', '        }else if(currentContent != null && currentContent.minfo.asset != null){', 'Null or {minfo_asset: null or {warnings}} descriptor for the current content.'),
        'current_file': a('Variant', '    void warnContext(@Nullable Content currentContent, @Nullable Fi currentFile, String error, Object... fmt){', 'Accepted and unused, exactly as in the Java body.'),
        'error': a('String', '        String formatted = Strings.format(error, fmt);', 'Format text with at-sign placeholders.'),
        'fmt': a('Array', '        String formatted = Strings.format(error, fmt);', 'Pre-stringified format args (arc Strings.stringify / String.valueOf, null as text null).'),
    }
    method_outputs = {
        'formatted': a('String', '        String formatted = Strings.format(error, fmt);', 'Strings.format result: sequential at-sign substitution, extra at-sign literal, extra args ignored.'),
        'log_message': a('String', '        Log.warn("[ContentPatcher] " + formatted);', 'Log.warn descriptor text; never invoked, fires on every route.'),
        'routed_to': a('String', '        if(currentlyApplyingPatch != null){', 'Warning route: patch, content_asset, current_content_asset or none, in Java branch order.'),
        'state': a('Dictionary', '            currentlyApplyingPatch.warnings.add(formatted);', 'Updated warn state copy with the warning appended on its route.'),
        'current_content': a('Variant', '            currentContent.minfo.asset.warnings.add(formatted);', 'Current content descriptor copy, warning appended to minfo_asset on that route.'),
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
        ('N2709', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2709', {})
    source_symbols.upsert_source_slice(GODOT, 'N2709', dict(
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
