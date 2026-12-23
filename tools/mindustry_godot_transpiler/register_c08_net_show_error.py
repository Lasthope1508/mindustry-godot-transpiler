"""Net.showError(Throwable) register (N2911, C8-48 SLOT-X2, canonical-only).

Presentation-descriptor frame (main-thread confirmed, N2827/N2828/N2910 precedent; bundle keys are descriptor outputs, no real translation needed): headless skips classification, UI and disconnect and only logs at the end, even for a null exception; non-headless a null exception throws at the cause walk and never reaches the log. The type comes from the deepest cause class, the base error is arc getFinalMessage (last non-null message along the chain) lowercased, and classification runs in Java order -- buffer under/overflow or a direct EOF cause is io (a deeper EOF is not), mismatch message, LZ4, or an index error whose stack top is in java.nio is mismatch (empty stack falls through, stack read only after the first two legs miss), port/invalid legs or a neatError containing address associated is invalidaddress (neatError built only when the earlier legs miss), refused/route/unknownhost type is unreachable, timeout type beats the alreadyconnected message, and any remaining non-empty error is the only isError leg showing the exception; named legs and the empty error show the connectfail format with the bundle text or empty string. Load fragment hides after either show, disconnect only as client, log last. FREE-check at HEAD d17abf9b: java_method exact/prefix 0-hit for Net.showError( (siblings handleException/setClientLoaded N2892, different names -- no twin, no shorthand-credit), characteristic body literals 0-hit in exact_exprs except owned generic lines not re-claimed (if(!headless){ exact owner N2775; ui.loadfrag.hide(); exact owner N2764; Log.err(e); strip owners incl. N2900; brace/else generic), registry stem boundary and GD symbol 0-hit, planned files absent, N2911 free in ledger/GOAL/registry/git log, ledger 2374 / registry 24247 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/Net.java'
PROOF = '/root/C08NetShowErrorProof'
OWNER = 'SourceNetState.source_net_show_error_state'
PREFIX = 'source_net_show_error_state'
TESTS = ['test_c08_net_show_error_registration', 'test_all_c08_net_show_error_input_evidence_is_exact', 'test_net_show_error_state', 'test_reference_graph_and_actual_c08_net_show_error']
SLICE_SOURCES = ['core/src/mindustry/net/Net.java']
EXACT_EXPRS = ['    public void showError(Throwable e){', '            Throwable t = e;', '            while(t.getCause() != null){', '                t = t.getCause();', '            String baseError = Strings.getFinalMessage(e);', '            String error = baseError == null ? "" : baseError.toLowerCase();', '            String type = t.getClass().toString().toLowerCase();', '            boolean isError = false;', '            if(e instanceof BufferUnderflowException || e instanceof BufferOverflowException || e.getCause() instanceof EOFException){', '                error = Core.bundle.get("error.io");', '            }else if(error.equals("mismatch") || e instanceof LZ4Exception || (e instanceof IndexOutOfBoundsException && e.getStackTrace().length > 0 && e.getStackTrace()[0].getClassName().contains("java.nio"))){', '                error = Core.bundle.get("error.mismatch");', '            }else if(error.contains("port out of range") || error.contains("invalid argument") || (error.contains("invalid") && error.contains("address")) || Strings.neatError(e).contains("address associated")){', '                error = Core.bundle.get("error.invalidaddress");', '            }else if(error.contains("connection refused") || error.contains("route to host") || type.contains("unknownhost")){', '                error = Core.bundle.get("error.unreachable");', '            }else if(type.contains("timeout")){', '                error = Core.bundle.get("error.timedout");', '            }else if(error.equals("alreadyconnected") || error.contains("connection is closed")){', '                error = Core.bundle.get("error.alreadyconnected");', '            }else if(!error.isEmpty()){', '                error = Core.bundle.get("error.any");', '                isError = true;', '            if(isError){', '                ui.showException("@error.any", e);', '                ui.showText("", Core.bundle.format("connectfail", error));', '            if(client()){', '                netClient.disconnectQuietly();']
JAVA_METHOD = 'Net.showError(Throwable)'
JAVA_CLASS = 'mindustry.net.Net'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Net.showError(Throwable) Windows Godot proof -- debt in GOAL.md section 5: the N2911 proof runs headless on Linux here and waits for a Windows Godot run.', 'Presentation-descriptor frame (main-thread confirmed, N2827/N2828/N2910 precedent): the exception is a node-chain descriptor (class_name, message, instanceof names, stack frames, cause) and bundle texts are callee results; GD itself computes getFinalMessage (last non-null chain message), the deepest-cause type, the full arc neatError string, and the connectfail substitution. Owned generic lines not re-claimed: if(!headless){ (exact owner N2775), ui.loadfrag.hide(); (exact owner N2764; strip owners N2755/N2764/N2777), Log.err(e); (strip owners N2730/N2735/N2742/N2762/N2774/N2794/N2812/N2836/N2854/N2858/N2900), brace/else generic.', 'Descriptor limits: lowercase is ASCII case folding (Java toLowerCase uses the default locale); the connectfail pattern models the doubled-brace escape and {0} only, not full MessageFormat grammar or its invalid-pattern throw; ui show, loadfrag hide, disconnect and log callee throws are not modeled, so their Java skip-the-rest ordering is pinned only for the null-exception throw. Bundle get of a missing key is the arc ???key??? placeholder, format of a missing connectfail pattern likewise.', 'FREE-check at HEAD d17abf9b: java_method exact/prefix 0-hit for Net.showError( (siblings handleException/setClientLoaded N2892, different names -- no twin, no shorthand-credit), characteristic body literals 0-hit in exact_exprs except owned generic lines above, registry stem boundary and GD symbol 0-hit, planned files absent, N2911 free in ledger/GOAL/registry/git log, ledger 2374 / registry 24247 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'headless': a('bool', '        if(!headless){', 'Vars.headless gate: true skips classification, UI and disconnect; only the final log runs, even for a null exception.'),
        'exception': a('Variant', '    public void showError(Throwable e){', 'Throwable node chain or null; each node carries class_name, message (String or null), instanceof names, stack_trace frames [class, method, line], and cause. Null non-headless throws at the cause walk before the log.'),
        'bundle_texts': a('Dictionary', 'Core.bundle.get("error.io")', 'Core.bundle callee results keyed by bundle key (error.* texts and the connectfail pattern); a missing key reads as the arc placeholder ???key???.'),
        'client': a('bool', '            if(client()){', 'client() callee result, read only non-headless after the load fragment hides; true disconnects quietly before the log.'),
    }
    method_outputs = {
        'ops': a('Array', '                ui.showText("", Core.bundle.format("connectfail", error));', 'Ordered descriptor ops: bundle_get, show_exception or bundle_format+show_text, loadfrag_hide, disconnect_quietly when client, log_err last; headless is log_err only, null non-headless is empty.'),
        'branch': a('String', 'if(e instanceof BufferUnderflowException || e instanceof BufferOverflowException || e.getCause() instanceof EOFException){', 'Classification leg in Java order: headless, io, mismatch, invalidaddress, unreachable, timedout, alreadyconnected, any, or none for an empty error or the null throw.'),
        'error_key': a('Variant', 'Core.bundle.get("error.io")', 'Bundle key assigned to error on a classified leg, or null for headless, none, and the null throw.'),
        'base_error': a('Variant', '            String baseError = Strings.getFinalMessage(e);', 'arc Strings.getFinalMessage(e): the last non-null message walking e then its causes, not simply the deepest message; null when every message is null or headless.'),
        'initial_error': a('Variant', '            String error = baseError == null ? "" : baseError.toLowerCase();', 'Error before classification: base_error lowercased, empty string when base_error is null; null headless or on the null throw. ASCII descriptor case folding.'),
        'error': a('Variant', '                error = Core.bundle.get("error.any");', 'Final error string: the bundle text on a classified leg, the initial error (possibly empty) on none, null headless or on the null throw.'),
        'type': a('Variant', '            String type = t.getClass().toString().toLowerCase();', 'Deepest cause class toString lowercased, class prefix included; drives the unknownhost and timeout legs. Null headless or on the null throw.'),
        'is_error': a('bool', '            boolean isError = false;', 'True only on the any leg; every named classification keeps it false and still shows formatted text.'),
        'deepest_class_name': a('Variant', '            while(t.getCause() != null){', 'Class name of t after walking causes to the deepest node, or null headless or on the null throw.'),
        'neat_error': a('Variant', 'Strings.neatError(e).contains("address associated")', 'arc Strings.neatError(e) built from the whole chain (simple names with Exception stripped, quoted messages, stack lines skipping MethodAccessor and Method frames), or null when short-circuit never evaluated it.'),
        'neat_error_evaluated': a('bool', 'Strings.neatError(e).contains("address associated")', 'True only when the io and mismatch legs missed and the first three invalid-address legs all missed, matching Java short-circuit.'),
        'stack_trace_checked': a('bool', 'e.getStackTrace().length > 0', 'True only when the mismatch message and LZ4 legs missed and e is an IndexOutOfBoundsException, so the stack top was read; an empty stack falls through.'),
        'shown': a('Variant', '            if(isError){', 'exception on the any leg, text on every other non-headless leg, null headless or on the null throw.'),
        'show_exception_title': a('Variant', '                ui.showException("@error.any", e);', 'Literal @error.any title passed with the original exception, or null when text is shown.'),
        'show_text_title': a('Variant', '                ui.showText("", Core.bundle.format("connectfail", error));', 'Empty-string title passed to showText, or null when the exception is shown.'),
        'show_text_body': a('Variant', 'Core.bundle.format("connectfail", error)', 'connectfail pattern with the doubled-brace escape collapsed and {0} replaced by the final error; a missing pattern is the placeholder with no substitution. Null when the exception is shown.'),
        'loadfrag_hidden': a('bool', '            ui.loadfrag.hide();', 'Load fragment hide runs after either show leg non-headless, before the client check; false headless or on the null throw. Owned generic line, deferred.'),
        'disconnected': a('bool', '                netClient.disconnectQuietly();', 'True only non-headless when client() holds; headless never disconnects.'),
        'log_err': a('bool', '        Log.err(e);', 'Final log runs on both legs including headless null; only the non-headless null throw skips it. Owned generic line, deferred.'),
        'thrown_error': a('Variant', '            while(t.getCause() != null){', 'NullPointerException when a non-headless null exception hits the cause walk, else null.'),
    }
    return method_inputs, method_outputs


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
        ('N2911', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2911', {})
    source_symbols.upsert_source_slice(GODOT, 'N2911', dict(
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
