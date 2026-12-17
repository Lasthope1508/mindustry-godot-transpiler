"""Control.playSector(Sector,Sector,WorldReloader) (N2838, SLOT-B17).

Control.playSector(Sector,Sector,WorldReloader) is one of six methods of N2838 (research C8-40 SLOT-B17, canonical-only -- no /type/ source, nothing mirrors).

Frame: entity/file descriptor confirmed by main thread at numbering N2838; entities/files/callee results are descriptor values, no live entity is ported; no F1-F6, no twin-register. Generic lines already owned by other slices are descriptor results here, not re-claimed as exact_exprs.

FREE-check 6 steps at HEAD f7ee1a87 (2026-12-17): java_method full-form 0-hit, prefix hits only sibling overloads already ported (World.loadMap(Map) N2776; Control.playMap/playSector shorthand N2737), bare shorthand only other classes, distinctive body lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2838 free. No twin.

GD home per draft stem: SourceGameHeadlessState.gd in Java order. Canonical-only: no /type/ source, no mirror. Pins: current save only when present and in game, preset quietUnlock, planet hide before slot branch and again after try, clearSave planet||campaign short-circuit, slot gate slot && !clearSectors && (!clearSave || hasCore), hadNoCore/cores-empty repopulate path with SectorDamage 1f and derelict/building/plan carry rules, spawn null early return skips final hide, SaveException recovery deletes slot and recurses two-arg, else playNewSector.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/Control.java'
PROOF = '/root/C08ControlPlaySectorReloaderProof'
OWNER = 'SourceGameHeadlessState.source_control_play_sector_reloader_state'
PREFIX = 'source_control_play_sector_reloader_state'
TESTS = ['test_c08_control_play_sector_reloader_registration', 'test_all_c08_control_play_sector_reloader_input_evidence_is_exact', 'test_control_play_sector_reloader_state', 'test_reference_graph_and_actual_c08_control_play_sector_reloader']
SLICE_SOURCES = ['core/src/mindustry/core/Control.java']
EXACT_EXPRS = ['    void playSector(@Nullable Sector origin, Sector sector, WorldReloader reloader){', '            if(saves.getCurrent() != null && state.isGame()){', '                control.saves.getCurrent().save();', '                control.saves.resetSave();', '                sector.preset.quietUnlock();', '            ui.planet.hide();', '            SaveSlot slot = sector.save;', '            sector.planet.setLastSector(sector);', '            boolean clearSave = sector.planet.clearSectorOnLose || sector.planet.campaignRules.clearSectorOnLose;', '            if(slot != null && !clearSectors && (!clearSave || sector.info.hasCore)){', '                    boolean hadNoCore = !sector.info.hasCore;', '                    reloader.begin();', '                    slot.load(world.makeSectorContext(sector));', '                    slot.setAutosave(true);', '                    state.rules.sector = sector;', '                    state.rules.cloudColor = sector.planet.landCloudColor;', '                    if(state.rules.defaultTeam.cores().isEmpty() || hadNoCore){', '                        if(clearSave || sector.info.spawnPosition == 0 || !sector.info.sectorDataMatches(sector)){', '                            playNewSector(origin, sector, reloader);', '                            int spawnPos = sector.info.spawnPosition;', '                            Tile spawn = world.tile(spawnPos);', '                            if(spawn == null){', '                            spawn.setBlock(sector.planet.defaultCore, state.rules.defaultTeam);', '                            SectorDamage.apply(1f);', '                            var previousPlans = state.rules.defaultTeam.data().plans.toArray(BlockPlan.class);', '                            var previousBuildings = state.rules.defaultTeam.data().buildings.<Building>toArray(Building.class);', '                            var previousDerelicts = Team.derelict.data().buildings.<Building>toArray(Building.class);', '                            logic.reset();', '                                corePositionOverride = spawnPos;', '                                for(var generatedDerelict : Team.derelict.data().buildings.<Building>toArray(Building.class)){', '                                    generatedDerelict.tile.remove();', '                                for(var build : previousDerelicts){', '                                    if(tile != null && tile.build == null && Build.validPlace(build.block, Team.derelict, build.tileX(), build.tileY(), build.rotation, false, false)){', '                                        tile.setBlock(build.block, Team.derelict, build.rotation, () -> build);', '                                    if(build.power != null){', '                                        build.power.graph = new PowerGraph();', '                                        build.power.links.clear();', '                                    if(tile != null && tile.build == null && Build.validPlace(build.block, state.rules.defaultTeam, build.tileX(), build.tileY(), build.rotation, false, false)){', '                                        build.addPlan(false, true);', '                                        tile.setBlock(build.block, state.rules.defaultTeam, build.rotation, () -> build);', '                                        build.changeTeam(Team.derelict);', '                                        build.dropped(); //TODO: call pickedUp too? this may screw up power networks in a major way as they refer to potentially deleted entities', '                                    if(build.isValid()){', '                                        build.updateProximity();', '                                for(var plan : previousPlans){', '                                    var build = world.build(plan.x, plan.y);', '                                    if(!(build != null && build.block == plan.block && build.tileX() == plan.x && build.tileY() == plan.y && build.team != state.rules.waveTeam)){', '                                        teamData.plans.add(plan);', '                                renderer.minimap.updateAll();', '                        state.set(State.playing);', '                        reloader.end();', '                }catch(SaveException e){', '                    sector.save = null;', '                    Time.runTask(10f, () -> ui.showErrorMessage("@save.corrupted"));', '                    slot.delete();', '                    playSector(origin, sector);', '                playNewSector(origin, sector, reloader);']
JAVA_METHOD = 'Control.playSector(Sector,Sector,WorldReloader)'
JAVA_CLASS = 'mindustry.core.Control'
DEFERRED = ['Control.playSector(Sector,Sector,WorldReloader) Windows Godot proof -- debt in GOAL.md section 5: the N2838 proof runs headless on Linux here and waits for a Windows Godot run.', 'Control.playSector(Sector,Sector,WorldReloader) FREE-check: FREE-check 6 steps at HEAD f7ee1a87 (2026-12-17): java_method full-form 0-hit, prefix hits only sibling overloads already ported (World.loadMap(Map) N2776; Control.playMap/playSector shorthand N2737), bare shorthand only other classes, distinctive body lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2838 free. No twin.', 'Frame: entity/file descriptor confirmed by main thread at numbering N2838; entities/files/callee results are descriptor values, no live entity is ported; no F1-F6, no twin-register. Canonical-only: no /type/ source, no mirror.', 'Generic lines owned by other slices are descriptor results only here, not re-claimed as exact_exprs.', 'GD home per draft stem: SourceGameHeadlessState.gd in Java order. Canonical-only: no /type/ source, no mirror.', 'Control.playSector(Sector,Sector,WorldReloader) live side effects are descriptor values only; no live entity/file object is ported, callee results precomputed.']

def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'origin': a('Variant', '    void playSector(@Nullable Sector origin, Sector sector, WorldReloader reloader){', 'Source-backed Control.playSector(Sector,Sector,WorldReloader) field origin.'),
        'sector': a('Dictionary', '    void playSector(@Nullable Sector origin, Sector sector, WorldReloader reloader){', 'Source-backed Control.playSector(Sector,Sector,WorldReloader) field sector.'),
        'reloader': a('Variant', '    void playSector(@Nullable Sector origin, Sector sector, WorldReloader reloader){', 'Source-backed Control.playSector(Sector,Sector,WorldReloader) field reloader.'),
        'context': a('Dictionary', '            boolean clearSave = sector.planet.clearSectorOnLose || sector.planet.campaignRules.clearSectorOnLose;', 'Source-backed Control.playSector(Sector,Sector,WorldReloader) field context.'),
    }
    method_outputs = {
        'ops': a('Array', '        ui.loadAnd(() -> {', 'Source-backed Control.playSector(Sector,Sector,WorldReloader) field ops.'),
        'clear_save': a('bool', '            boolean clearSave = sector.planet.clearSectorOnLose || sector.planet.campaignRules.clearSectorOnLose;', 'Source-backed Control.playSector(Sector,Sector,WorldReloader) field clear_save.'),
        'branch': a('String', '            if(slot != null && !clearSectors && (!clearSave || sector.info.hasCore)){', 'Source-backed Control.playSector(Sector,Sector,WorldReloader) field branch.'),
        'sector_save': a('Variant', '                    sector.save = null;', 'Source-backed Control.playSector(Sector,Sector,WorldReloader) field sector_save.'),
        'returned_early': a('bool', '                            if(spawn == null){', 'Source-backed Control.playSector(Sector,Sector,WorldReloader) field returned_early.'),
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
    entries = [('N2838', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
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
    existing = ledger.get('N2838', {})
    source_symbols.upsert_source_slice(GODOT, 'N2838', dict(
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
