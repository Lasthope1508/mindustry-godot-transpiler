"""ArcNetProvider.sendClient(Object,boolean) register (N2893, C8-45 SLOT-B2, canonical-only).

Descriptor frame: reliable sends TCP, unreliable UDP; buffer over/underflow routes to net.showError(e) and is swallowed, any other error propagates.
FREE-check at HEAD 4a8e1a63: ledger 2356 / registry 23622 before slice, N2893 free, planned files absent, GD symbol source_arc_net_provider_send_client_state 0-hit. Canonical-only: java_source is net/, no mirror contract touched. GD home SourceNetState.
"""

import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/ArcNetProvider.java'
PROOF = '/root/C08ArcNetProviderSendClientProof'
OWNER = 'SourceNetState.source_arc_net_provider_send_client_state'
PREFIX = 'source_arc_net_provider_send_client_state'
TESTS = ['test_c08_arc_net_provider_send_client_registration', 'test_all_c08_arc_net_provider_send_client_input_evidence_is_exact', 'test_arc_net_provider_send_client_state', 'test_reference_graph_and_actual_c08_arc_net_provider_send_client']
SLICE_SOURCES = ['core/src/mindustry/net/ArcNetProvider.java']
EXACT_EXPRS = ['    public void sendClient(Object object, boolean reliable){', '                client.sendTCP(object);', '                client.sendUDP(object);', '        }catch(BufferOverflowException | BufferUnderflowException e){', '            net.showError(e);']
JAVA_METHOD = 'ArcNetProvider.sendClient(Object,boolean)'
JAVA_CLASS = 'mindustry.net.ArcNetProvider'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['ArcNetProvider.sendClient(Object,boolean) Windows Godot proof -- debt in GOAL.md section 5: the N2893 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame: net.showError(e) is the presentation leg (later slice) and client.sendTCP/sendUDP are arc Client legs; only routing and swallow-vs-propagate behavior is ported. The if(reliable)/else scaffolding lines are generic and not claimed.', 'FREE-check at HEAD 4a8e1a63: java_method ArcNetProvider.sendClient(Object,boolean) 0-hit exact/prefix (bare-name hits are other classes), body literals checked in exact_exprs, registry stem and GD symbol source_arc_net_provider_send_client_state 0-hit, planned files absent, N2893 free, ledger 2356 / registry 23622 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'object': a('Variant', '    public void sendClient(Object object, boolean reliable){', 'Packet object passed through by identity.'),
        'reliable': a('bool', '    public void sendClient(Object object, boolean reliable){', 'Reliable selects TCP over UDP.'),
        'send_error': a('String', '        }catch(BufferOverflowException | BufferUnderflowException e){', 'Precomputed send failure kind, empty when the send succeeds.'),
    }
    method_outputs = {
        'ops': a('Array', '                client.sendTCP(object);', 'Send op, plus show_error op on buffer failure.'),
        'error': a('Variant', '            net.showError(e);', 'Null on success or swallowed buffer failure; the error kind otherwise.'),
        'shown_error': a('bool', '            net.showError(e);', 'True only when the buffer failure was shown and swallowed.'),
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
        ('N2893', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2893', {})
    source_symbols.upsert_source_slice(GODOT, 'N2893', dict(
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
