"""GameService.registerEvents() (N2840, SLOT-C9 part 1).

GameService.registerEvents() is the sole method of N2840 (research C8-40 SLOT-C9 split one method per slice by main thread; DataImagePacker.pack waits for its own slice; canonical-only -- no /type/ source, nothing mirrors).

Frame: event descriptor confirmed by main thread at numbering N2840; block/content/settings inputs and handler legs are descriptor values, no live entity/event object is ported; no F1-F6, no twin-register. Generic lines already owned by other slices are descriptor results here, not re-claimed as exact_exprs.

FREE-check 6 steps at HEAD 082ffd31 (2026-12-17): java_method full-form + prefix + bare shorthand 0-hit, distinctive body lines 0-hit in ledger exact_exprs (generic campaign/loop/trigger lines owned by other slices excluded, not re-claimed), registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2840 free, ledger 2303 / registry 22077 before slice. No twin.

GD home per draft stem: SourceGameServiceState.gd in Java order (between checkAllBlocks 78 and checkUpdate 554). Canonical-only: no /type/ source, no mirror. Pins: transport/block filters (category/planet/vanilla/shown, synthetic non-core), settings built sets, t5 set, checkAllBlocks Erekir before Serpulo, timer 2s, immediate completion order, mods null short-circuit, router emoji bundle equality, all-captured vacuous leg, 52 registrations in Java order with checkUnlocks run after the Research/Unlock listeners, handler campaign gates, block-build-end chain with evolving built set and save, sector-capture legs, stat ops and save counts.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/service/GameService.java'
PROOF = '/root/C08GameServiceRegisterEventsProof'
OWNER = 'SourceGameServiceState.source_game_service_register_events_state'
PREFIX = 'source_game_service_register_events_state'
TESTS = ['test_c08_game_service_register_events_registration', 'test_all_c08_game_service_register_events_input_evidence_is_exact', 'test_game_service_register_events_state', 'test_reference_graph_and_actual_c08_game_service_register_events']
SLICE_SOURCES = ['core/src/mindustry/service/GameService.java']
EXACT_EXPRS = ['    private void registerEvents(){', '        allTransportSerpulo = content.blocks().select(b -> b.category == Category.distribution && b.isOnPlanet(Planets.serpulo) && b.isVanilla() && b.buildVisibility == BuildVisibility.shown).toArray(Block.class);', '        allTransportErekir = content.blocks().select(b -> b.category == Category.distribution && b.isOnPlanet(Planets.erekir) && b.isVanilla() && b.buildVisibility == BuildVisibility.shown).toArray(Block.class);', '        allSerpuloBlocks = content.blocks().select(b -> b.synthetic() && b.isOnPlanet(Planets.serpulo) && b.isVanilla() && !(b instanceof CoreBlock) && b.buildVisibility == BuildVisibility.shown).toArray(Block.class);', '        allErekirBlocks = content.blocks().select(b -> b.synthetic() && b.isOnPlanet(Planets.erekir) && b.isVanilla() && !(b instanceof CoreBlock) && b.buildVisibility == BuildVisibility.shown).toArray(Block.class);', '        unitsBuilt = Core.settings.getJson("units-built" , ObjectSet.class, String.class, ObjectSet::new);', '        blocksBuilt = Core.settings.getJson("blocks-built" , ObjectSet.class, String.class, ObjectSet::new);', '        t5s = ObjectSet.with(UnitTypes.omura, UnitTypes.reign, UnitTypes.toxopid, UnitTypes.eclipse, UnitTypes.oct, UnitTypes.corvus);', '        checkAllBlocks(allBlocksErekir, allErekirBlocks);', '        checkAllBlocks(allBlocksSerpulo, allSerpuloBlocks);', '        float updateInterval = 2f;', '        Timer.schedule(this::checkUpdate, updateInterval, updateInterval);', '        if(Items.thorium.unlocked()) obtainThorium.complete();', '        if(Items.titanium.unlocked()) obtainTitanium.complete();', '        if(SectorPresets.origin.sector.isCaptured()){', '            completeErekir.complete();', '        if(SectorPresets.planetaryTerminal.sector.isCaptured()){', '            completeSerpulo.complete();', '        if(mods != null && mods.list().size > 0){', '        if(Core.bundle.get("ok").equals(Blocks.router.emoji()+Blocks.router.emoji())){', '            routerLanguage.complete();', '        if(!Planets.serpulo.sectors.contains(s -> !s.isCaptured())){', '            captureAllSectors.complete();', '        Events.run(Trigger.openConsole, () -> openConsole.complete());', '        Events.run(Trigger.unitCommandAttack, () -> {', '                issueAttackCommand.complete();', '        Events.on(UnitDestroyEvent.class, e -> {', '                if(e.unit.team != Vars.player.team()){', '                    SStat.unitsDestroyed.add();', '                        SStat.bossesDefeated.add();', '        Events.on(TurnEvent.class, e -> {', '            for(Planet planet : content.planets()){', '                for(Sector sec : planet.sectors){', '                        for(ExportStat v : sec.info.production.values()){', '                            if(v.mean > 0) total += v.mean * 60;', '            SStat.maxProduction.max(Math.round(total));', '        Events.run(Trigger.update, () -> {', '            if(campaign() && !hoverUnitLiquid.isAchieved() && Core.graphics.getFrameId() % 20 == 0){', '                var units = state.rules.defaultTeam.data().getUnits(UnitTypes.elude);', '                        if(unit.floorOn().isLiquid){', '                            hoverUnitLiquid.complete();', '            if(campaign() && !player.dead() && player.unit().type.canBoost && player.unit().elevation >= 0.25f){', '        Events.run(Trigger.unitCommandBoost, () -> {', '        Events.run(Trigger.newGame, () -> Core.app.post(() -> {', '            if(campaign() && player.core() != null && player.core().items.total() >= 10 * 1000){', '        Events.on(BuildingBulletDestroyEvent.class, e -> {', '            if(campaign() && e.build.block == Blocks.scatter && e.build.team == state.rules.waveTeam && e.bullet.owner instanceof Unit u && u.type == UnitTypes.flare && u.team == player.team()){', '                destroyScatterFlare.complete();', '        Events.on(BlockBuildEndEvent.class, e -> {', '            if(campaign() && state.rules.sector == SectorPresets.groundZero.sector && e.tile.block() == Blocks.coreNucleus){', '                nucleusGroundZero.complete();', '            if(campaign() && e.unit != null && e.unit.team == state.rules.defaultTeam && !e.breaking){', '                if(e.tile.block() == Blocks.router && e.tile.build.proximity.contains(t -> t.block == Blocks.router)){', '                if(e.tile.block() == Blocks.groundFactory){', '                    buildGroundFactory.complete();', '                if((e.tile.build instanceof AttributeCrafterBuild a && a.attrsum > 0) || (e.tile.build instanceof SolidPumpBuild sp && sp.boost > 0)){', '                    boostBuildingFloor.complete();', '                if(!allTransportOneMap.isAchieved()){', '                    Block[] allTransports = state.rules.sector.planet == Planets.erekir ? allTransportErekir : allTransportSerpulo;', '                    for(var block : allTransports){', '                        if(state.rules.defaultTeam.data().getCount(block) == 0){', '                        allTransportOneMap.complete();', '                if(e.tile.block() == Blocks.mendProjector) buildMendProjector.complete();', '                if(e.tile.block() == Blocks.overdriveProjector) buildOverdriveProjector.complete();', '                if(e.tile.block() == Blocks.waterExtractor){', '                    if(e.tile.getLinkedTiles(tmpTiles).contains(t -> t.floor().liquidDrop == Liquids.water)){', '                        buildWexWater.complete();', '                if(blocksBuilt.add(e.tile.block().name)){', '                    if(state.rules.sector.planet == Planets.erekir){', '                        checkAllBlocks(allBlocksErekir, allErekirBlocks);', '                        checkAllBlocks(allBlocksSerpulo, allSerpuloBlocks);', '                    if(blocksBuilt.contains("meltdown") && blocksBuilt.contains("spectre") && blocksBuilt.contains("foreshadow")){', '                        buildMeltdownSpectre.complete();', '                if(!circleConveyor.isAchieved() && e.tile.block() instanceof Conveyor){', '                        for(int i = 0; i < 4; i++){', '                            checked.add(current.pos());', '                            if(current.build == null) break check;', '                            Tile next = current.nearby(current.build.rotation);', '                            if(next != null && next.block() instanceof Conveyor){', '                        if(current == e.tile && checked.size == 4){', '                            circleConveyor.complete();', '            if(campaign() && e.unit != null && e.unit.isLocal() && e.breaking){', '                if(e.tile.block().breakSound == Sounds.rockBreak){', '                    SStat.bouldersDeconstructed.add();', '            for(var planet : content.planets()){', '                for(var sector : planet.sectors){', '                        total += sector.items().total;', '            SStat.totalCampaignItems.max(total);', '        Events.on(SectorLaunchLoadoutEvent.class, e -> {', '            if(e.sector.planet == Planets.serpulo && !schematics.isDefaultLoadout(e.loadout)){', '                launchCoreSchematic.complete();', '        Events.on(UnitCreateEvent.class, e -> {', '            if(campaign() && e.unit.team == state.rules.defaultTeam){', '                if(unitsBuilt.add(e.unit.type.name)){', '                    SStat.unitTypesBuilt.max(content.units().count(u -> unitsBuilt.contains(u.name) && !u.isHidden()));', '                if(t5s.contains(e.unit.type)){', '        Events.on(SaveLoadEvent.class, e -> Core.app.post(() -> Core.app.post(() -> {', '                for(UnitType type : Vars.content.units()){', '                    var all = state.rules.defaultTeam.data().getUnits(type);', '                    if(all != null && all.size > 0){', '                        if(unitsBuilt.add(type.name)){', '        Events.on(UnitControlEvent.class, e -> {', '            if(e.unit instanceof BlockUnitc unit && unit.tile().block == Blocks.router){', '            if(e.unit instanceof BlockUnitc unit && unit.tile() instanceof TurretBuild){', '                controlTurret.complete();', '        Events.on(SchematicCreateEvent.class, e -> {', '            SStat.schematicsCreated.add();', '        Events.on(BlockDestroyEvent.class, e -> {', '            if(campaign() && e.tile.team() != player.team()){', '                SStat.blocksDestroyed.add();', '        Events.on(MapMakeEvent.class, e -> SStat.mapsMade.add());', '        Events.on(MapPublishEvent.class, e -> SStat.mapsPublished.add());', '        Events.on(UnlockEvent.class, e -> {', '            if(e.content == Items.thorium) obtainThorium.complete();', '            if(e.content == Items.titanium) obtainTitanium.complete();', '        Events.run(Trigger.openWiki, openWiki::complete);', '        Events.run(Trigger.importMod, installMod::complete);', '        Events.run(Trigger.exclusionDeath, dieExclusion::complete);', '        Events.on(UnitDrownEvent.class, e -> {', '            if(campaign() && e.unit.isPlayer()){', '        trigger(Trigger.impactPower, powerupImpactReactor);', '        trigger(Trigger.flameAmmo, useFlameAmmo);', '        trigger(Trigger.turretCool, coolTurret);', '        trigger(Trigger.suicideBomb, suicideBomb);', '        trigger(Trigger.blastGenerator, blastGenerator);', '        trigger(Trigger.forceProjectorBreak, breakForceProjector);', '        trigger(Trigger.neoplasmReact, neoplasmWater);', '        trigger(Trigger.shockwaveTowerUse, shockwaveTowerUse);', '        Events.run(Trigger.enablePixelation, enablePixelation::complete);', '        Events.run(Trigger.thoriumReactorOverheat, () -> {', '                SStat.reactorsOverheated.add();', '        Events.on(GeneratorPressureExplodeEvent.class, e -> {', '            if(campaign() && e.build.block == Blocks.neoplasiaReactor){', '                neoplasiaExplosion.complete();', '        trigger(Trigger.shock, shockWetEnemy);', '        trigger(Trigger.blastFreeze, blastFrozenUnit);', '        Events.on(UnitBulletDestroyEvent.class, e -> {', '            if(state.isCampaign() && player != null && player.team() == e.bullet.team){', '                if(e.bullet.owner instanceof WallBuild){', '                    killEnemyPhaseWall.complete();', '                if(e.unit.type == UnitTypes.eclipse && e.bullet.owner instanceof TurretBuild turret && turret.block == Blocks.duo){', '                    killEclipseDuo.complete();', '                if(e.bullet.type instanceof MassDriverBolt){', '                    killMassDriver.complete();', '        Events.on(LaunchItemEvent.class, e -> {', '                launchItemPad.complete();', '        Events.on(PickupEvent.class, e -> {', '            if(e.carrier.isPlayer() && campaign() && e.unit != null && t5s.contains(e.unit.type)){', '            if(campaign() && e.unit.team() == player.team()){', '        Events.on(SectorLaunchEvent.class, e -> {', '            SStat.timesLaunched.add();', '            SStat.itemsLaunched.add(e.stack.amount);', '        Events.on(WaveEvent.class, e -> {', '                SStat.maxWavesSurvived.max(Vars.state.wave);', '                if(state.stats.buildingsBuilt == 0 && state.wave >= 10){', '                    survive10WavesNoBlocks.complete();', '        Events.on(PlayerJoin.class, e -> {', '                SStat.maxPlayersServer.max(Groups.player.size());', '        Runnable checkUnlocks = () -> {', '            if(Blocks.router.unlocked()) researchRouter.complete();', '            if(!TechTree.all.contains(t -> t.content.locked())){', '            if(Blocks.microProcessor.unlocked()) researchLogic.complete();', '        Events.on(ResearchEvent.class, e -> checkUnlocks.run());', '        Events.on(UnlockEvent.class, e -> checkUnlocks.run());', '        Events.on(WinEvent.class, e -> {', '        Events.on(ClientPreConnectEvent.class, e -> {', '            if(e.host != null && !e.host.address.startsWith("steam:") && !e.host.address.startsWith("192.")){', '                joinCommunityServer.complete();', '        Events.on(SectorCaptureEvent.class, e -> {', '            if(e.sector.isBeingPlayed() || net.client()){', '                if(Vars.state.wave <= 5 && state.rules.attackMode){', '                    defeatAttack5Waves.complete();', '                if(state.stats.buildingsDestroyed == 0){', '                    captureNoBlocksBroken.complete();', '            if(Vars.state.rules.attackMode){', '            if(!e.sector.isBeingPlayed() && !net.client()){', '                captureBackground.complete();', '            if(e.sector.planet == Planets.serpulo && !e.sector.planet.sectors.contains(s -> !s.hasBase())){', '                captureAllSectors.complete();', '            if(e.sector.planet == Planets.erekir && e.sector.preset != null && e.sector.preset.isLastSector){', '                completeErekir.complete();', '            if(e.sector.planet == Planets.serpulo && e.sector.preset != null && e.sector.preset.isLastSector){', '                completeSerpulo.complete();', '            if(e.sector.planet == Planets.serpulo){', '                SStat.sectorsControlled.set(e.sector.planet.sectors.count(Sector::hasBase));', '        Events.on(PayloadDropEvent.class, e -> {', '            if(campaign() && e.unit != null && e.carrier.team == state.rules.defaultTeam && state.rules.waveTeam.cores().contains(c -> c.within(e.unit, state.rules.enemyCoreBuildRadius))){', '                dropUnitsCoreZone.complete();', '        Events.on(ClientChatEvent.class, e -> {', '            if(e.message.contains(Iconc.alphaaaa + "")){', '                useAnimdustryEmoji.complete();']
JAVA_METHOD = 'GameService.registerEvents()'
JAVA_CLASS = 'mindustry.service.GameService'
DEFERRED = ['GameService.registerEvents() Windows Godot proof -- debt in GOAL.md section 5: the N2840 proof runs headless on Linux here and waits for a Windows Godot run.', 'GameService.registerEvents() FREE-check: FREE-check 6 steps at HEAD 082ffd31 (2026-12-17): java_method full-form + prefix + bare shorthand 0-hit, distinctive body lines 0-hit in ledger exact_exprs (generic lines owned by other slices excluded, not re-claimed), registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2840 free. No twin.', 'Frame: event descriptor confirmed by main thread at numbering N2840; SLOT-C9 split one method per slice, DataImagePacker.pack deferred to its own slice; descriptor values only, no live entity/event object ported; no F1-F6, no twin-register. Canonical-only: no /type/ source, no mirror.', 'Generic lines owned by other slices are descriptor results only here, not re-claimed as exact_exprs.', 'GD home per draft stem: SourceGameServiceState.gd in Java order. Canonical-only: no /type/ source, no mirror.', 'GameService.registerEvents() live side effects are descriptor values only; handler legs evaluated from context event descriptors in supplied order, built sets evolve across events.']

def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'context': a('Dictionary', '    private void checkUpdate(){', 'Source-backed GameService.registerEvents() field context.')
    }
    method_outputs = {
        'completed': a('Array', '        if(Items.thorium.unlocked()) obtainThorium.complete();', 'Source-backed GameService.registerEvents() field completed.'),
        'registrations': a('Array', '        Events.run(Trigger.openConsole, () -> openConsole.complete());', 'Source-backed GameService.registerEvents() field registrations.'),
        'event_completed': a('Array', '                issueAttackCommand.complete();', 'Source-backed GameService.registerEvents() field event_completed.'),
        'stat_ops': a('Array', '                    SStat.unitsDestroyed.add();', 'Source-backed GameService.registerEvents() field stat_ops.')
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
    entries = [('N2840', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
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
    existing = ledger.get('N2840', {})
    source_symbols.upsert_source_slice(GODOT, 'N2840', dict(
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
