"""CrashHandler.writeException(Throwable) register (N2907, C8-48 SLOT-C1, canonical-only).

Descriptor frame: the stack-trace text is the e.printStackTrace(pw) output descriptor; StringWriter and PrintWriter are ops only, with no explicit close or flush, matching the Java body. A null exception NPEs at printStackTrace after both writers exist, modeled as threw with null text. Private method slotted normally per the private kick precedent N2901.
FREE-check at HEAD 72559c33: ledger 2370 / registry 23976 before slice, N2907 free, planned files absent, GD symbols 0-hit, java_method exact/prefix 0-hit, distinctive body literals 0-hit in exact_exprs (generic try/catch lines owned by N2734/N2754/N2759/N2768/N2788/N2807/N2839/N2841/N2852/N2855/N2858 and e.printStackTrace(); owned N2774/N2839, deferred not re-claimed; the OS.username.equals("anuke") fragment inside a different line owned by N2738 is not a decl+body twin). Canonical-only: java_source is net/, no /type/, mirror contracts untouched at 127. GD home SourceNetState; createReport/log/handle inserted before get_mod_cause and writeException after get_matches, Java order. Draft lines match upstream.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/CrashHandler.java'
PROOF = '/root/C08CrashHandlerWriteExceptionProof'
OWNER = 'SourceNetState.source_crash_handler_write_exception_state'
PREFIX = 'source_crash_handler_write_exception_state'
TESTS = ['test_c08_crash_handler_write_exception_registration', 'test_all_c08_crash_handler_write_exception_input_evidence_is_exact', 'test_crash_handler_write_exception_state', 'test_reference_graph_and_actual_c08_crash_handler_write_exception']
SLICE_SOURCES = ['core/src/mindustry/net/CrashHandler.java']
EXACT_EXPRS = ['    private static String writeException(Throwable e){', '        StringWriter sw = new StringWriter();', '        PrintWriter pw = new PrintWriter(sw);', '        e.printStackTrace(pw);', '        return sw.toString();']
JAVA_METHOD = 'CrashHandler.writeException(Throwable)'
JAVA_CLASS = 'mindustry.net.CrashHandler'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['CrashHandler.writeException(Throwable) Windows Godot proof -- debt in GOAL.md section 5: the N2907 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame: the stack-trace text is the e.printStackTrace(pw) output descriptor; StringWriter and PrintWriter are ops only, with no explicit close or flush, matching the Java body. A null exception NPEs at printStackTrace after both writers exist, modeled as threw with null text. Private method slotted normally per the private kick precedent N2901.', 'FREE-check at HEAD 72559c33: ledger 2370 / registry 23976 before slice, N2907 free, planned files absent, GD symbols 0-hit, java_method exact/prefix 0-hit, distinctive body literals 0-hit in exact_exprs (generic try/catch lines owned by N2734/N2754/N2759/N2768/N2788/N2807/N2839/N2841/N2852/N2855/N2858 and e.printStackTrace(); owned N2774/N2839, deferred not re-claimed; the OS.username.equals("anuke") fragment inside a different line owned by N2738 is not a decl+body twin). Canonical-only: java_source is net/, no /type/, mirror contracts untouched at 127. GD home SourceNetState; createReport/log/handle inserted before get_mod_cause and writeException after get_matches, Java order. Draft lines match upstream.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'exception_present': a('bool', '    private static String writeException(Throwable e){', 'Whether e is non-null; null NPEs at e.printStackTrace(pw).'),
        'stack_trace_text': a('String', '        e.printStackTrace(pw);', 'The printStackTrace(PrintWriter) output text descriptor.')
    }
    method_outputs = {
        'text': a('Variant', '        return sw.toString();', 'sw.toString() result, or null when the null exception threw.'),
        'threw': a('bool', '        e.printStackTrace(pw);', 'Whether e.printStackTrace(pw) threw on a null exception.'),
        'ops': a('Array', '        StringWriter sw = new StringWriter();', 'Ordered ops: string_writer, print_writer, print_stack_trace; never close or flush.')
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
        ('N2907', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2907', {})
    source_symbols.upsert_source_slice(GODOT, 'N2907', dict(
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
