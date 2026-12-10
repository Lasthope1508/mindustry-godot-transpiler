"""Mods.LoadRun.compareTo(LoadRun) (N2671, bundled).

Mods.LoadRun.compareTo(LoadRun) (Mods.java:908-912, inner class LoadRun at Mods.java:896) is a pure two-level String.compareTo: mod name first, file name only on an exact tie. Frame: the four name strings precomputed. GD implements Java String.compareTo exactly (first differing char difference, else length difference) via a local helper -- GD String comparison operators do not return the Java int.

NOT a twin-register: java_method `Mods.LoadRun.compareTo(LoadRun)` is 0-hit in the ledger and every
distinctive body line is 0-hit in ledger exact_exprs (main-thread
FREE-check plus body-literal check at HEAD 55fda52c); shared decl or
class lines are decl-share, not a body twin. One slice source for the
method itself: core/src/mindustry/mod/Mods.java (canonical-only bundle -- no /type/ java_source,
no mirror contract).

Bundled-slice note: this script registers ONLY Mods.LoadRun.compareTo(LoadRun). The other eight
methods of N2671 have their own register scripts and merge into the
SAME N2671 ledger entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the N1800/N1999 precedent); the merge
is idempotent and order preserving, so the scripts run in draft order.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/Mods.java'
PROOF = '/root/C08ModsLoadRunCompareToProof'
OWNER = 'SourceModsState.source_mods_load_run_compare_to_state'
TESTS = ['test_c08_mods_load_run_compare_to_registration', 'test_all_c08_mods_load_run_compare_to_input_evidence_is_exact', 'test_mods_load_run_compare_to_state', 'test_reference_graph_and_actual_c08_mods_load_run_compare_to']
SLICE_SOURCES = ['core/src/mindustry/mod/Mods.java']
EXACT_EXPRS = ['        class LoadRun implements Comparable<LoadRun>{', '            public int compareTo(LoadRun l){', '                int mod = this.mod.name.compareTo(l.mod.name);', '                if(mod != 0) return mod;', '                return this.file.name().compareTo(l.file.name());']
JAVA_METHOD = 'Mods.LoadRun.compareTo(LoadRun)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Mods.LoadRun.compareTo(LoadRun) Windows Godot proof -- debt in GOAL.md section 5: the N2671 proof runs headless on Linux here and waits for a Windows Godot run.', 'Mods.LoadRun.compareTo(LoadRun) is CLEAN, verified at HEAD 55fda52c: java_method `Mods.LoadRun.compareTo(LoadRun)` is 0-hit in the ledger, every distinctive body line is 0-hit in ledger exact_exprs, and the registry has 0 `source_mods_load_run_compare_to` symbols before this slice. No twin-register needed.', 'Frame (C8-32 SLOT-A1): Mods.LoadRun.compareTo(LoadRun) (Mods.java:908-912, inner class LoadRun at Mods.java:896) is a pure two-level String.compareTo: mod name first, file name only on an exact tie. Frame: the four name strings precomputed. GD implements Java String.compareTo exactly (first differing char difference, else length difference) via a local helper -- GD String comparison operators do not return the Java int.', 'The other eight methods of the N2671 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Mods.LoadRun.compareTo(LoadRun).', 'Canonical-only bundle: no /type/ java_source among the nine methods, so no mirror contract is created for N2671.']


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
        'mod_name': a('String', '                int mod = this.mod.name.compareTo(l.mod.name);', 'This LoadRun mod name (Mods.java:909), precomputed from mod.name.'),
        'other_mod_name': a('String', '                int mod = this.mod.name.compareTo(l.mod.name);', 'The other LoadRun mod name (Mods.java:909), precomputed from l.mod.name.'),
        'file_name': a('String', '                return this.file.name().compareTo(l.file.name());', 'This LoadRun file name (Mods.java:911), precomputed from file.name().'),
        'other_file_name': a('String', '                return this.file.name().compareTo(l.file.name());', 'The other LoadRun file name (Mods.java:911), precomputed from l.file.name().'),
    }
    method_outputs = {
        'compare_to': a('int', '                if(mod != 0) return mod;', 'The Java String.compareTo result (Mods.java:909-911): mod name decides first; the file name only breaks an exact mod-name tie. Exact int value, not just sign.'),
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
        ('N2671', OWNER, 'source_mods_load_run_compare_to', JAVA_FILE, 'mindustry.mod.Mods', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Mods.LoadRun.compareTo(LoadRun) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Mods.LoadRun.compareTo(LoadRun) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2671', {})
    source_symbols.upsert_source_slice(GODOT, 'N2671', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.mod.Mods'),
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
