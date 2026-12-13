"""Achievement.complete() register (N2738, bundled).

Achievement.complete() (core/src/mindustry/service/Achievement.java) is one of the six bundled methods of N2738
(batch C8-52 slice 3/5, research C8-36 SLOT-B3, Tier B, CANONICAL-ONLY).
Frame: state descriptor {completed, service_achieved, ui_present, consolefrag_present, console_shown, username} + service-call descriptor list; the console guard keeps the exact Java condition and short-circuit order; complete() itself never sets completed (only the isAchieved cache write lands).

NOT a twin-register: java_method `Achievement.complete()` is 0-hit in the ledger (exact,
shorthand and raw-type forms) and every distinctive body line is 0-hit as a
full exact_expr line and as a substring, so the decl+body pair is clean. The
registry has 0 `source_achievement_complete_state` symbols before this slice.

Bundled-slice note: this script registers ONLY Achievement.complete(). The other
methods of N2738 have their own register scripts and merge into the SAME
N2738 ledger entry (combined java_method / godot_owner / runtime_proof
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
JAVA_FILE = 'core/src/mindustry/service/Achievement.java'
JAVA_CLASS = 'mindustry.service.Achievement'
PROOF = '/root/C08AchievementCompleteProof'
OWNER = 'SourceGameServiceState.source_achievement_complete_state'
PREFIX = 'source_achievement_complete_state'
TESTS = ['test_c08_achievement_complete_registration', 'test_all_c08_achievement_complete_input_evidence_is_exact', 'test_achievement_complete_state', 'test_reference_graph_and_actual_c08_achievement_complete']
SLICE_SOURCES = ['core/src/mindustry/service/Achievement.java']
EXACT_EXPRS = ['public enum Achievement{', '    public void complete(){', '        if(!isAchieved()){', '            if(ui != null && ui.consolefrag != null && ui.consolefrag.shown() && !OS.username.equals("anuke") && this != openConsole) return;', '            service.completeAchievement(name());', '            service.storeStats();']
JAVA_METHOD = 'Achievement.complete()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Achievement.complete() Windows Godot proof -- debt in GOAL.md section 5: the N2738 proof runs headless on Linux here and waits for a Windows Godot run.', 'Achievement.complete() is CLEAN, verified at HEAD 8047bb18: java_method exact/shorthand/raw-type 0-hit in the ledger and every distinctive body line 0-hit as a full exact_expr line and as a substring, so the decl+body pair is clean. Registry stem source_achievement_complete_state 0-hit before this slice. No twin-register needed.', 'Frame: state descriptor {completed, service_achieved, ui_present, consolefrag_present, console_shown, username} + service-call descriptor list; the console guard keeps the exact Java condition and short-circuit order; complete() itself never sets completed (only the isAchieved cache write lands). (research C8-36 SLOT-B3 descriptor-frame).', 'The other methods of the N2738 bundle (Achievement.complete(), Achievement.uncomplete(), Achievement.checkCompletion(), Achievement.isAchieved(), SStat.max(int), SStat.set(int)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Achievement.complete().', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2738.', 'Stem follows the home convention (source_sstat_get_state precedent, N2628): sstat not s_stat.']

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
        'name': a('String', '    public void complete(){', 'Achievement enum name() forwarded to the service calls.'),
        'completed': a('bool', '        if(!isAchieved()){', 'Cached completed flag read by isAchieved().'),
        'service_achieved': a('bool', '        if(!isAchieved()){', 'Precomputed service.isAchieved(name()) result, consulted only when the cache is false.'),
        'ui_present': a('bool', '            if(ui != null && ui.consolefrag != null && ui.consolefrag.shown() && !OS.username.equals("anuke") && this != openConsole) return;', 'Whether ui != null in the console guard.'),
        'consolefrag_present': a('bool', '            if(ui != null && ui.consolefrag != null && ui.consolefrag.shown() && !OS.username.equals("anuke") && this != openConsole) return;', 'Whether ui.consolefrag != null in the console guard.'),
        'console_shown': a('bool', '            if(ui != null && ui.consolefrag != null && ui.consolefrag.shown() && !OS.username.equals("anuke") && this != openConsole) return;', 'Precomputed ui.consolefrag.shown() in the console guard.'),
        'username': a('Variant', '            if(ui != null && ui.consolefrag != null && ui.consolefrag.shown() && !OS.username.equals("anuke") && this != openConsole) return;', 'OS.username token; null throws only when the guard reaches the equals leg.'),
    }
    method_outputs = {
        'name': a('String', '    public void complete(){', 'Achievement name echoed.'),
        'completed': a('bool', '        if(!isAchieved()){', 'Completed cache after the isAchieved() call inside complete(); complete() never sets it true itself.'),
        'achieved': a('bool', '        if(!isAchieved()){', 'The isAchieved() result gating the body.'),
        'blocked_by_console': a('bool', '            if(ui != null && ui.consolefrag != null && ui.consolefrag.shown() && !OS.username.equals("anuke") && this != openConsole) return;', 'True when the dev-console guard returns early.'),
        'throws': a('bool', '            if(ui != null && ui.consolefrag != null && ui.consolefrag.shown() && !OS.username.equals("anuke") && this != openConsole) return;', 'True when a null username reaches OS.username.equals (Java NPE).'),
        'calls': a('Array', '            service.completeAchievement(name());', 'Service-call descriptors in Java order: completeAchievement then storeStats, empty when achieved or blocked.'),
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
        ('N2738', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2738', {})
    source_symbols.upsert_source_slice(GODOT, 'N2738', dict(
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
