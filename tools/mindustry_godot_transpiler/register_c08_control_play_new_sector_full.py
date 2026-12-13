"""Control.playNewSector(Sector, Sector, WorldReloader, WorldParams, Runnable) register (N2752, bundled).

Control.playNewSector(Sector, Sector, WorldReloader, WorldParams, Runnable) (core/src/mindustry/core/Control.java:569-587) is one of the two bundled
methods of N2752 (batch C8-55, C8-36 SLOT-C1, Tier C, CANONICAL-ONLY).
Frame (draft C8-36 SLOT-C1): the FULL five-arg body behind the N2737 three-arg delegate (the short overload body is not re-quoted; GD symbol carries the _full suffix). origin/sector/reloader/params/before_play descriptors by identity, origin and before_play nullable; WorldReloader is descriptor-only (net Tier C transferred to the Windows line -- its body is NOT ported or quoted here); attempts incremented in GD; descriptor ops in exact Java order, before_play op only when non-null.

NOT a twin-register: the five-arg java_method is 0-hit in the ledger (exact, shorthand and
raw-type forms; N2737 holds only the three-arg overload) and every distinctive decl/body line is 0-hit in ledger
exact_exprs except the generic state.set(State.playing); line shared with N2730 (generic literal, decl+body pair decides); the class line is decl-share only, so the decl+body pair is
clean. No twin-register needed.
One slice source for the method itself: core/src/mindustry/core/Control.java.

Bundled-slice note: this script registers ONLY Control.playNewSector(Sector, Sector, WorldReloader, WorldParams, Runnable). The other
method of N2752 (World.endMapLoad()) has its own register script
and merges into the SAME N2752 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order preserving, so the
scripts run in draft order. CANONICAL-ONLY: no java_source is under
/type/, so NO mirror contract is created in the type
JSONs for this bundle.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/Control.java'
PROOF = '/root/C08ControlPlayNewSectorFullProof'
OWNER = 'SourceGameHeadlessState.source_control_play_new_sector_full_state'
TESTS = ['test_c08_control_play_new_sector_full_registration', 'test_all_c08_control_play_new_sector_full_input_evidence_is_exact', 'test_control_play_new_sector_full_state', 'test_reference_graph_and_actual_c08_control_play_new_sector_full']
SLICE_SOURCES = ['core/src/mindustry/core/Control.java']
EXACT_EXPRS = ['public class Control implements ApplicationListener, Loadable{', '    public void playNewSector(@Nullable Sector origin, Sector sector, WorldReloader reloader, WorldParams params, @Nullable Runnable beforePlay){', '        reloader.begin();', '        world.loadSector(sector, params);', '        state.rules.sector = sector;', '        sector.info.origin = origin;', '        sector.info.destination = origin;', '        sector.info.attempts ++;', '        if(beforePlay != null){', '            beforePlay.run();', '        logic.play();', '        control.saves.saveSector(sector);', '        Events.fire(new SectorLaunchEvent(sector));', '        Events.fire(Trigger.newGame);', '        reloader.end();', '        state.set(State.playing);']
JAVA_METHOD = 'Control.playNewSector(Sector, Sector, WorldReloader, WorldParams, Runnable)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Control.playNewSector(Sector, Sector, WorldReloader, WorldParams, Runnable) Windows Godot proof -- debt in GOAL.md section 5: the N2752 proof runs headless on Linux here and waits for a Windows Godot run.', 'Control.playNewSector(Sector, Sector, WorldReloader, WorldParams, Runnable) is CLEAN, verified at HEAD fbee181a: the five-arg java_method is 0-hit in the ledger (exact, shorthand and raw-type forms; N2737 holds only the three-arg overload) and every distinctive decl/body line is 0-hit in ledger exact_exprs except the generic state.set(State.playing); line shared with N2730 (generic literal, decl+body pair decides). No twin-register needed.', 'Frame (C8-36 SLOT-C1): full five-arg body behind the N2737 three-arg delegate, GD symbol suffixed _full; descriptors by identity, origin/before_play nullable; WorldReloader descriptor-only (net Tier C, Windows line, body not ported or quoted); attempts incremented in GD; ops in exact Java order.', 'The other method of the N2752 bundle is a separate GD function in the same slice, with its own register script -- this script ports ONLY Control.playNewSector(Sector, Sector, WorldReloader, WorldParams, Runnable).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2752.']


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
        'origin': a('Variant', '        sector.info.origin = origin;', 'Origin sector descriptor, nullable, identity passthrough.'),
        'sector': a('Variant', '        world.loadSector(sector, params);', 'Sector descriptor, identity passthrough.'),
        'reloader': a('Variant', '        reloader.begin();', 'WorldReloader descriptor only (net Tier C, Windows line); identity passthrough.'),
        'params': a('Variant', '        world.loadSector(sector, params);', 'WorldParams descriptor, identity passthrough.'),
        'before_play': a('Variant', '        if(beforePlay != null){', 'beforePlay runnable descriptor, nullable; op emitted only when non-null.'),
        'attempts': a('int', '        sector.info.attempts ++;', 'sector.info.attempts before the increment.'),
    }
    method_outputs = {
        'ops': a('Array', '        reloader.begin();', 'Descriptor ops in exact Java order from reloader_begin to state_playing.'),
        'attempts': a('int', '        sector.info.attempts ++;', 'sector.info.attempts after the GD increment.'),
        'origin': a('Variant', '        sector.info.destination = origin;', 'Origin descriptor, identity passthrough (destination equals origin).'),
        'sector': a('Variant', '        state.rules.sector = sector;', 'Sector descriptor, identity passthrough.'),
        'reloader': a('Variant', '        reloader.end();', 'WorldReloader descriptor, identity passthrough.'),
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
        ('N2752', OWNER, 'source_control_play_new_sector_full_state', JAVA_FILE, 'mindustry.core.Control', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Control.playNewSector(Sector, Sector, WorldReloader, WorldParams, Runnable) state from Control.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Control.playNewSector(Sector, Sector, WorldReloader, WorldParams, Runnable) state from Control.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2752', {})
    source_symbols.upsert_source_slice(GODOT, 'N2752', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.core.Control'),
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
