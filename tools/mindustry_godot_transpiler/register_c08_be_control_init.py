"""BeControl.init() register (N2909, C8-48 SLOT-C3, canonical-only).

Descriptor frame (timer/file delegate, SteamAdmin N2905 precedent; active() N2630 callee-result): Timer.schedule(60,60) only when active, fire-time condition (clientLoaded || headless) && checkUpdates && !mobile with a no-op done callback; the becopy branch is independent of active() -- delete every parent file except self in findAll order (delete boolean ignored), then copyTo(dest) (dest/name when dest is a directory); setup/delete/copy throws are swallowed with printStackTrace, a delete throw keeps earlier deletions and skips the copy. GD placement follows Java order (init 41-62 between active 33-35 and checkUpdate 65-88), not the brief's 'after is_update_available' wording -- deviation recorded. FREE-check at HEAD 0c83c58c: java_method exact/prefix 0-hit for BeControl.init() and BeControl.checkUpdate(Boolc) (siblings active/isUpdateAvailable N2630, different names -- no twin, no shorthand-credit), characteristic body literals 0-hit in exact_exprs except owned generic lines not re-claimed (init decl owned by N2688/N2739/N2800/N2816 decl-share; try/catch/e.printStackTrace()/brace/});/}else{ generic), registry stem boundary and GD symbol 0-hit, planned files absent, N2909 free in ledger/GOAL/registry/git log, ledger 2372 / registry 24076 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/BeControl.java'
PROOF = '/root/C08BeControlInitProof'
OWNER = 'SourceNetState.source_be_control_init_state'
PREFIX = 'source_be_control_init_state'
TESTS = ['test_c08_be_control_init_registration', 'test_all_c08_be_control_init_input_evidence_is_exact', 'test_be_control_init_state', 'test_reference_graph_and_actual_c08_be_control_init']
SLICE_SOURCES = ['core/src/mindustry/net/BeControl.java']
EXACT_EXPRS = ['        if(active()){', '            Timer.schedule(() -> {', '                if((Vars.clientLoaded || headless) && checkUpdates && !mobile){', '                    checkUpdate(t -> {});', '            }, updateInterval, updateInterval);', '        if(OS.hasProp("becopy")){', '                Fi dest = Fi.get(OS.prop("becopy"));', '                Fi self = Fi.get(BeControl.class.getProtectionDomain().getCodeSource().getLocation().toURI().getPath());', '                for(Fi file : self.parent().findAll(f -> !f.equals(self))) file.delete();', '                self.copyTo(dest);']
JAVA_METHOD = 'BeControl.init()'
JAVA_CLASS = 'mindustry.net.BeControl'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['BeControl.init() Windows Godot proof -- debt in GOAL.md section 5: the N2909 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame: active is the active() callee result; client_loaded/headless/check_updates/mobile are the values read when the timer callback fires; parent_files is the recursive findAll universe under self.parent() in walk order, filtered by path equality with self (Fi.equals is type+path, same type assumed); becopy_setup_stage/error model a throw while resolving dest/self or in findAll (findAll completes before any delete, so zero deletions); delete_throw_index/error and delete_false_indexes model file.delete() throwing vs returning false (return ignored); copy_error models copyTo throwing. Owned generic lines not re-claimed: the init decl (decl-share, owned by N2688 et al.), try/catch/e.printStackTrace()/braces.', 'Deviation: GD order follows Java order -- init/checkUpdate sit between active (33-35) and isUpdateAvailable (91-93); the slice brief said after is_update_available, which contradicts Java order 41/65 < 91.', 'FREE-check at HEAD 0c83c58c: java_method exact/prefix 0-hit for BeControl.init() and BeControl.checkUpdate(Boolc) (siblings active/isUpdateAvailable N2630, different names -- no twin, no shorthand-credit), characteristic body literals 0-hit in exact_exprs except owned generic lines not re-claimed (init decl owned by N2688/N2739/N2800/N2816 decl-share; try/catch/e.printStackTrace()/brace/});/}else{ generic), registry stem boundary and GD symbol 0-hit, planned files absent, N2909 free in ledger/GOAL/registry/git log, ledger 2372 / registry 24076 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'active': a('bool', '        if(active()){', 'active() callee result (N2630): the timer is scheduled only when true; the becopy branch runs regardless.'),
        'client_loaded': a('bool', 'if((Vars.clientLoaded || headless) && checkUpdates && !mobile)', 'Vars.clientLoaded read at callback fire time, not schedule time.'),
        'headless': a('bool', 'if((Vars.clientLoaded || headless) && checkUpdates && !mobile)', 'Headless flag read at fire time; clientLoaded or headless satisfies the first leg.'),
        'check_updates': a('bool', 'if((Vars.clientLoaded || headless) && checkUpdates && !mobile)', 'checkUpdates field at fire time (showUpdateDialog clears it); false suppresses the check.'),
        'mobile': a('bool', 'if((Vars.clientLoaded || headless) && checkUpdates && !mobile)', 'Mobile flag at fire time; mobile suppresses the check even when loaded.'),
        'has_becopy': a('bool', '        if(OS.hasProp("becopy")){', 'Whether the becopy system property is set; independent of active().'),
        'becopy_dest': a('Variant', 'Fi dest = Fi.get(OS.prop("becopy"));', 'becopy property path resolved as the copy destination Fi.'),
        'dest_is_directory': a('bool', '                self.copyTo(dest);', 'Whether dest is a directory: Fi.copyTo then targets dest.child(self name) instead of dest itself.'),
        'self_path': a('Variant', 'Fi self = Fi.get(BeControl.class.getProtectionDomain().getCodeSource().getLocation().toURI().getPath());', 'Code-source path of the running jar, resolved as the self Fi; excluded from deletion by path equality.'),
        'parent_files': a('Array', 'self.parent().findAll(f -> !f.equals(self))', 'Recursive findAll universe under self.parent() in walk order; the filter drops entries equal to self.'),
        'becopy_setup_stage': a('String', '            try{', 'Stage of a setup throw before the delete loop: dest, self or find_all; empty when setup succeeds.'),
        'becopy_setup_error': a('Variant', '            }catch(Throwable e){', 'Throwable name thrown during dest/self resolution or findAll, or null; swallowed after printStackTrace with zero deletions.'),
        'delete_throw_index': a('int', 'for(Fi file : self.parent().findAll(f -> !f.equals(self))) file.delete();', 'Index into the filtered delete list where file.delete() throws; -1 for no throw. Earlier deletions stay, copy never runs.'),
        'delete_throw_error': a('Variant', '            }catch(Throwable e){', 'Throwable name from the throwing delete, or null; swallowed after printStackTrace.'),
        'delete_false_indexes': a('Array', 'file.delete();', 'Filtered-list indexes where delete() returns false; the boolean is ignored and the copy still runs.'),
        'copy_error': a('Variant', '                self.copyTo(dest);', 'Throwable name from self.copyTo(dest), or null; swallowed after printStackTrace, deletions already done.'),
    }
    method_outputs = {
        'timer_scheduled': a('bool', '            Timer.schedule(() -> {', 'True only when active: Timer.schedule is registered; becopy does not depend on it.'),
        'timer_delay': a('Variant', '            }, updateInterval, updateInterval);', 'Schedule delay, the updateInterval constant 60, or null when not scheduled.'),
        'timer_interval': a('Variant', '            }, updateInterval, updateInterval);', 'Repeat interval, the same updateInterval constant 60, or null when not scheduled.'),
        'fire_condition_met': a('Variant', '                if((Vars.clientLoaded || headless) && checkUpdates && !mobile){', 'Fire-time condition (clientLoaded || headless) && checkUpdates && !mobile, or null when no timer was scheduled.'),
        'fire_check_update_called': a('bool', '                    checkUpdate(t -> {});', 'Whether a timer fire with the given fire-time inputs calls checkUpdate.'),
        'fire_done_callback': a('Variant', '                    checkUpdate(t -> {});', 'The done callback passed to checkUpdate: the no-op lambda t -> {} ignoring the result, or null when not called.'),
        'ops': a('Array', '            Timer.schedule(() -> {', 'Ordered synchronous ops: timer_schedule, delete per file, copy_to, becopy_setup_throw/print_stack_trace markers. The async fire is reported via fire_* fields.'),
        'delete_attempted': a('Array', 'for(Fi file : self.parent().findAll(f -> !f.equals(self))) file.delete();', 'Files delete() was attempted on, in findAll order, up to and including a throwing delete.'),
        'deleted_files': a('Array', 'file.delete();', 'Files actually deleted: attempted minus false returns and the throwing entry.'),
        'remaining_files': a('Array', 'self.parent().findAll(f -> !f.equals(self))', 'Parent files left after init: parent_files minus deleted_files, order preserved, self always remains.'),
        'copy_attempted': a('bool', '                self.copyTo(dest);', 'Whether self.copyTo(dest) was reached: becopy set, setup ok, no delete throw.'),
        'copy_target': a('Variant', '                self.copyTo(dest);', 'Effective copy destination: dest, or dest/self-name when dest is a directory; null when copy not attempted.'),
        'copy_done': a('bool', '                self.copyTo(dest);', 'Whether copyTo completed without throwing.'),
        'swallowed_error': a('Variant', '            }catch(Throwable e){', 'Caught Throwable name from setup, delete or copy, or null; init never rethrows it.'),
        'print_stack_trace': a('bool', '                e.printStackTrace();', 'Whether the catch printed the stack trace: exactly when a Throwable was swallowed.'),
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
        ('N2909', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2909', {})
    source_symbols.upsert_source_slice(GODOT, 'N2909', dict(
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
