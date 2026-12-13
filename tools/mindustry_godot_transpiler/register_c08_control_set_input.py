"""Control.setInput(InputHandler) register (N2750, bundled).

Control.setInput(InputHandler) is one of the five bundled Control placement/unlock/input methods of N2750 (batch C8-54, C8-36 SLOT-B15, Tier B, canonical-only).
Frame (draft C8-36 SLOT-B15): processor-present flag precomputed + block carry-over by identity; remove()/add() are op descriptors (callee bodies NOT ported or quoted).

NOT a twin-register: java_method `Control.setInput(InputHandler)` is 0-hit in
the ledger (exact, shorthand and raw-type forms) and the distinctive decl/body lines are 0-hit
in ledger exact_exprs (FREE-check at HEAD 02266006). One slice source
for the method itself: core/src/mindustry/core/Control.java.

Bundled-slice note: this script registers ONLY
Control.setInput(InputHandler). The other four methods of N2750 (Control.forcePlaceAll(); Control.configurePlaced(); Control.placeLandBuild(Building); Control.checkAutoUnlocks(); Control.setInput(InputHandler))
have their own register scripts and merge into the SAME
N2750 ledger entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order
preserving, so the scripts run in draft order. Canonical-only:
bundle java_source contains no /type/, no merged type contract.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/Control.java'
JAVA_CLASS = 'mindustry.core.Control'
PROOF = '/root/C08ControlSetInputProof'
OWNER = 'SourceGameHeadlessState.source_control_set_input_state'
PREFIX = 'source_control_set_input'
TESTS = ['test_c08_control_set_input_registration', 'test_all_c08_control_set_input_input_evidence_is_exact', 'test_control_set_input_state', 'test_reference_graph_and_actual_c08_control_set_input']
SLICE_SOURCES = ['core/src/mindustry/core/Control.java']
EXACT_EXPRS = ['    public void setInput(InputHandler newInput){', '        Block block = input.block;', '        boolean added = Core.input.getInputProcessors().contains(input);', '        input.remove();', '        this.input = newInput;', '        newInput.block = block;', '        if(added){', '            newInput.add();']
JAVA_METHOD = 'Control.setInput(InputHandler)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Control.setInput(InputHandler) Windows Godot proof -- debt in GOAL.md section 5: the N2750 proof runs headless on Linux here and waits for a Windows Godot run.', 'Control.setInput(InputHandler) is CLEAN, verified at HEAD 02266006: java_method `Control.setInput(InputHandler)` is 0-hit in the ledger (exact, shorthand and raw-type forms), the distinctive decl/body lines are 0-hit in ledger exact_exprs (only generic call-line shares noted in the frame), and the registry has 0 `source_control_set_input` symbols before this slice. No twin-register needed.', 'Frame (C8-36 SLOT-B15): processor-present flag precomputed + block carry-over by identity; remove()/add() are op descriptors (callee bodies NOT ported or quoted). GD returns the result in the Dictionary envelope and never mutates frame inputs. Stem by home convention source_control_set_input (draft stem control_set_input), home SourceGameHeadlessState.gd (existing Control home).', 'TRAP (conditional add, unconditional remove): old handler always removes; new handler only adds when the old one was a registered processor; block carries over even when null.', 'The other four methods of the N2750 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Control.setInput(InputHandler).', 'Canonical-only: bundle java_source (core) contains no /type/, so no merged contract is hand-added to the type JSONs.']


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
        'old_input': a('Variant', '        Block block = input.block;', 'Current input handler descriptor by identity.'),
        'new_input': a('Variant', '    public void setInput(InputHandler newInput){', 'Replacement input handler descriptor by identity.'),
        'block': a('Variant', '        Block block = input.block;', 'Block carried over from old input, identity incl. null.'),
        'processor_present': a('bool', '        boolean added = Core.input.getInputProcessors().contains(input);', 'Precomputed contains(input) flag for the old handler.'),
    }
    method_outputs = {
        'input': a('Variant', '        this.input = newInput;', 'The new input handler.'),
        'block': a('Variant', '        newInput.block = block;', 'Carried-over block assigned to the new handler.'),
        'ops': a('Array', '            newInput.add();', 'remove/add ops in Java order; add only when processor_present.'),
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
        ('N2750', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2750', {})
    source_symbols.upsert_source_slice(GODOT, 'N2750', dict(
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
