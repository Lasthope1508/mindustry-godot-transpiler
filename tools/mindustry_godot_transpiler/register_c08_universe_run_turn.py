"""Universe.runTurn() (N2839, SLOT-B18).

Universe.runTurn() is one of six methods of N2839 (research C8-40 SLOT-B18, canonical-only -- no /type/ source, nothing mirrors).

Frame: entity/settings descriptor confirmed by main thread at numbering N2839; thread run() modeled as one descriptor iteration; entities/settings/callee results are descriptor values, no live entity/thread is ported; no F1-F6, no twin-register. Generic lines already owned by other slices are descriptor results here, not re-claimed as exact_exprs.

FREE-check 6 steps at HEAD 8de311c0 (2026-12-17): java_method full-form + prefix + bare shorthand (update/run/init only other classes) 0-hit for the six methods, distinctive body lines 0-hit in ledger exact_exprs (generic decl/try/else/save lines owned by other slices excluded, not re-claimed), registry stem_state 0-hit, planned files absent, GD symbols 0-hit, N2839 free. No twin.

GD home per draft stem: SourceUniverseState.gd in Java order. Canonical-only: no /type/ source, no mirror. Pins: turn pre-increment, newSecondsPassed trunc, planet updateGroup skip short-circuit, legacy clear/export passes before third, production cap and checkNegative, export mean cap, attacked minutesCaptured reset/frozen, invasion count/chance/waveMax played vs unplayed, TurnEvent then save.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/Universe.java'
PROOF = '/root/C08UniverseRunTurnProof'
OWNER = 'SourceUniverseState.source_universe_run_turn_state'
PREFIX = 'source_universe_run_turn_state'
TESTS = ['test_c08_universe_run_turn_registration', 'test_all_c08_universe_run_turn_input_evidence_is_exact', 'test_universe_run_turn_state', 'test_reference_graph_and_actual_c08_universe_run_turn']
SLICE_SOURCES = ['core/src/mindustry/game/Universe.java']
EXACT_EXPRS = ['    public void runTurn(){', '        turn++;', '        int newSecondsPassed = (int)(turnDuration / 60);', '        Planet current = state.getPlanet();', '            if(current != null && current != planet && !current.updateGroup.contains(planet) && !planet.updateGroup.contains(current)){', '            if(planet.campaignRules.legacyLaunchPads){', '                    if(sector.hasBase() && !sector.isBeingPlayed()){', '                        sector.info.lastImported.clear();', '                    if(sector.hasBase() && !sector.isBeingPlayed() && !sector.isAttacked()){', '                        if(sector.info.destination != null){', '                            Sector to = sector.info.destination;', '                            if(to.hasBase() && to.planet == planet){', '                                ItemSeq items = new ItemSeq();', '                                sector.info.export.each((item, stat) -> items.add(item, (int)(stat.mean * newSecondsPassed)));', '                                to.addItems(items);', '                                to.info.lastImported.add(items);', '                if(sector.hasBase()){', '                    if(sector.info.importRateCache != null){', '                        sector.info.refreshImportRates(planet);', '                    if(sector.isAttacked()){', '                        sector.info.minutesCaptured = 0;', '                        sector.info.minutesCaptured += turnDuration / 60 / 60;', '                    if(!sector.isAttacked()){', '                        if(!sector.isBeingPlayed()){', '                            sector.info.production.each((item, stat) -> sector.info.items.add(item, Math.min((int)(stat.mean * newSecondsPassed), sector.info.storageCapacity - sector.info.items.get(item))));', '                            if(planet.campaignRules.legacyLaunchPads){', '                                    if(sector.info.items.get(item) <= 0 && sector.info.production.get(item, ExportStat::new).mean < 0 && stat.mean > 0){', '                                        stat.mean = Math.min(sector.info.lastImported.get(item) / (float)newSecondsPassed, stat.mean);', '                            sector.info.items.checkNegative();', '                            sector.saveInfo();', '                        if(sector.planet.campaignRules.sectorInvasion && sector.info.minutesCaptured > invasionGracePeriod && sector.info.hasSpawns){', '                            int count = sector.near().count(s -> s.hasEnemyBase() && !s.hasBase() && (s.preset == null || !s.preset.requireUnlock));', '                            if(count > 0 && Mathf.chance(baseInvasionChance * (0.8f + (count - 1) * 0.3f))){', '                                int waveMax = Math.max(sector.info.winWave, sector.isBeingPlayed() ? state.wave : sector.info.wave) + Mathf.random(2, 4) * 5;', '                                if(sector.isBeingPlayed()){', '                                    state.rules.winWave = waveMax;', '                                    state.rules.waves = true;', '                                    state.rules.attackMode = false;', '                                    planet.campaignRules.apply(planet, state.rules); //enabling waves may force changes in campaign rules', '                                    if(net.server()){', '                                        Call.setRules(state.rules);', '                                    sector.info.winWave = waveMax;', '                                    sector.info.waves = true;', '                                    sector.info.attack = false;', '                                    sector.saveInfo();', '                                Events.fire(new SectorInvasionEvent(sector));', '        Events.fire(new TurnEvent());']
JAVA_METHOD = 'Universe.runTurn()'
JAVA_CLASS = 'mindustry.game.Universe'
DEFERRED = ['Universe.runTurn() Windows Godot proof -- debt in GOAL.md section 5: the N2839 proof runs headless on Linux here and waits for a Windows Godot run.', 'Universe.runTurn() FREE-check: FREE-check 6 steps at HEAD 8de311c0 (2026-12-17): java_method full-form + prefix + bare shorthand (update/run/init only other classes) 0-hit for the six methods, distinctive body lines 0-hit in ledger exact_exprs (generic decl/try/else/save lines owned by other slices excluded, not re-claimed), registry stem_state 0-hit, planned files absent, GD symbols 0-hit, N2839 free. No twin.', 'Frame: entity/settings descriptor confirmed by main thread at numbering N2839; thread run() modeled as one descriptor iteration; entities/settings/callee results are descriptor values, no live entity/thread is ported; no F1-F6, no twin-register. Canonical-only: no /type/ source, no mirror.', 'Generic lines owned by other slices are descriptor results only here, not re-claimed as exact_exprs.', 'GD home per draft stem: SourceUniverseState.gd in Java order. Canonical-only: no /type/ source, no mirror.', 'Universe.runTurn() live side effects are descriptor values only; no live entity/thread object is ported, callee results precomputed.']

def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'context': a('Dictionary', '    public void runTurn(){', 'Source-backed Universe.runTurn() field context.')
    }
    method_outputs = {
        'turn': a('int', '        turn++;', 'Source-backed Universe.runTurn() field turn.'),
        'new_seconds_passed': a('int', '        int newSecondsPassed = (int)(turnDuration / 60);', 'Source-backed Universe.runTurn() field new_seconds_passed.'),
        'planets': a('Array', '            if(current != null && current != planet && !current.updateGroup.contains(planet) && !planet.updateGroup.contains(current)){', 'Source-backed Universe.runTurn() field planets.'),
        'ops': a('Array', '                        sector.info.lastImported.clear();', 'Source-backed Universe.runTurn() field ops.'),
        'events': a('Array', '        Events.fire(new TurnEvent());', 'Source-backed Universe.runTurn() field events.'),
        'save_called': a('bool', '        Events.fire(new TurnEvent());', 'Source-backed Universe.runTurn() field save_called.'),
        'transfers': a('Array', '                                to.addItems(items);', 'Source-backed Universe.runTurn() field transfers.')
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
    entries = [('N2839', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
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
    existing = ledger.get('N2839', {})
    source_symbols.upsert_source_slice(GODOT, 'N2839', dict(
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
