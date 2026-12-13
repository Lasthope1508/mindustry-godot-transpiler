"""SStat.add(int) register (N2739, bundled).

SStat.add(int) (core/src/mindustry/service/SStat.java) is one of the six bundled methods of N2739
(batch C8-52 slice 4/5, research C8-36 SLOT-B4, Tier B, CANONICAL-ONLY).
Frame: add delegates to the sibling B3 set() port with the precomputed get() plus amount, int32-wrapped like the Java int addition; achievements visited-order + service-call descriptor lists come from set().

NOT a twin-register: java_method `SStat.add(int)` is 0-hit in the ledger (exact,
shorthand and raw-type forms) and every distinctive body line is 0-hit as a
full exact_expr line and as a substring, so the decl+body pair is clean. The
registry has 0 `source_sstat_add_state` symbols before this slice.

Bundled-slice note: this script registers ONLY SStat.add(int). The other
methods of N2739 have their own register scripts and merge into the SAME
N2739 ledger entry (combined java_method / godot_owner / runtime_proof
joined with "; ", the N1800/N1999 precedent); the merge is idempotent and
order preserving, so the scripts run in draft order. CANONICAL-ONLY: no
java_source is under /type/, so NO mirror contract is created in the type
JSONs for this bundle.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/service/SStat.java'
JAVA_CLASS = 'mindustry.service.SStat'
PROOF = '/root/C08SStatAddProof'
OWNER = 'SourceGameServiceState.source_sstat_add_state'
PREFIX = 'source_sstat_add_state'
TESTS = ['test_c08_sstat_add_registration', 'test_all_c08_sstat_add_input_evidence_is_exact', 'test_sstat_add_state', 'test_reference_graph_and_actual_c08_sstat_add']
SLICE_SOURCES = ['core/src/mindustry/service/SStat.java']
EXACT_EXPRS = ['public enum SStat{', '    public void add(int amount){', '        set(get() + amount);']
JAVA_METHOD = 'SStat.add(int)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['SStat.add(int) Windows Godot proof -- debt in GOAL.md section 5: the N2739 proof runs headless on Linux here and waits for a Windows Godot run.', 'SStat.add(int) is CLEAN, verified at HEAD f40ad011: java_method exact/shorthand/raw-type 0-hit in the ledger and every distinctive body line 0-hit as a full exact_expr line and as a substring, so the decl+body pair is clean. Registry stem source_sstat_add_state 0-hit before this slice. No twin-register needed.', 'Frame: add delegates to the sibling B3 set() port with the precomputed get() plus amount, int32-wrapped like the Java int addition; achievements visited-order + service-call descriptor lists come from set(). (research C8-36 SLOT-B4 descriptor-frame).', 'The other methods of the N2739 bundle (SStat.add(int), SStat.add(), GameService.init(), GameService.checkAllBlocks(Achievement, Block[]), GameService.save(), GameService.trigger(Trigger, Achievement)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY SStat.add(int).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2739.', 'Stem follows the home convention (source_sstat_get_state precedent, N2628; source_sstat_max/set_state, N2738): sstat not s_stat.']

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
        'name': a('String', '    public void add(int amount){', 'SStat enum name() forwarded to setStat.'),
        'amount': a('int', '    public void add(int amount){', 'Amount added to the current stat value.'),
        'current_value': a('int', '        set(get() + amount);', 'Precomputed get() result before the addition.'),
        'achievements': a('Array', '        set(get() + amount);', 'Achievement descriptors in Achievement.all visited order for the delegated set().'),
        'ui_present': a('bool', '        set(get() + amount);', 'Whether ui != null for delegated console guards.'),
        'consolefrag_present': a('bool', '        set(get() + amount);', 'Whether ui.consolefrag != null for delegated guards.'),
        'console_shown': a('bool', '        set(get() + amount);', 'Precomputed console shown flag.'),
        'username': a('Variant', '        set(get() + amount);', 'OS.username token for delegated guards.'),
    }
    method_outputs = {
        'name': a('String', '    public void add(int amount){', 'SStat name echoed.'),
        'amount': a('int', '    public void add(int amount){', 'Amount echoed.'),
        'current_value': a('int', '        set(get() + amount);', 'Precomputed get() echoed.'),
        'new_value': a('int', '        set(get() + amount);', 'Int32-wrapped get() + amount handed to set().'),
        'throws': a('bool', '        set(get() + amount);', 'True when a delegated checkCompletion leg throws and stops the loop.'),
        'calls': a('Array', '        set(get() + amount);', 'Service-call descriptors from the delegated set() in Java order.'),
        'achievements': a('Array', '        set(get() + amount);', 'Visited achievement results from the delegated set().'),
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
        ('N2739', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2739', {})
    source_symbols.upsert_source_slice(GODOT, 'N2739', dict(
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
