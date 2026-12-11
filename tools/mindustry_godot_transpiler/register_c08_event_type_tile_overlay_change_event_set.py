"""EventType.TileOverlayChangeEvent.set(Tile, Floor, Floor) register (N2699, bundled).

EventType.TileOverlayChangeEvent.set(Tile, Floor, Floor) (core/src/mindustry/game/EventType.java) is one of the thirteen bundled
methods of N2699 (batch C8-44, C8-34 SLOT-A5, Tier A, CANONICAL-ONLY).
Frame (draft C8-34 SLOT-A5): event Dictionary mutated in place and returned as itself (Java return this, identity pinned); fields are descriptor tokens stored by identity. The set method only assigns fields and returns this -- it does NOT fire any event, so it is not part of the event-bus exclusion.

NOT a twin-register: java_method `EventType.TileOverlayChangeEvent.set(Tile, Floor, Floor)` is 0-hit in the ledger (exact, shorthand and raw-type forms) and the decl+body pair is clean in ledger exact_exprs (generic shared lines and the class line are decl-share, not twins). The registry has 0 `source_event_type_tile_overlay_change_event_set_state` symbols before this slice. No twin-register needed.
One slice source for the method itself: core/src/mindustry/game/EventType.java.

Bundled-slice note: this script registers ONLY EventType.TileOverlayChangeEvent.set(Tile, Floor, Floor). The other
twelve methods of N2699 (Maps.setShuffleMode(ShuffleMode); Maps.setMapProvider(MapProvider); Maps.setNextMapOverride(Map); Saves.resetSave(); ContentLoader.setCurrentMod(LoadedMod); ContentLoader.setTemporaryMapper(MappableContent[][]); EventType.BuildDamageEvent.set(Building, Bullet); EventType.TilePreChangeEvent.set(Tile); EventType.TileChangeEvent.set(Tile); EventType.TileFloorChangeEvent.set(Tile, Floor, Floor); EventType.BuildTeamChangeEvent.set(Team, Building); EventType.UnitDamageEvent.set(Unit, Bullet)) have their own register scripts
and merge into the SAME N2699 ledger entry (combined java_method /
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
JAVA_FILE = 'core/src/mindustry/game/EventType.java'
PROOF = '/root/C08EventTypeTileOverlayChangeEventSetProof'
OWNER = 'SourceGameState.source_event_type_tile_overlay_change_event_set_state'
TESTS = ['test_c08_event_type_tile_overlay_change_event_set_registration', 'test_all_c08_event_type_tile_overlay_change_event_set_input_evidence_is_exact', 'test_event_type_tile_overlay_change_event_set_state', 'test_reference_graph_and_actual_c08_event_type_tile_overlay_change_event_set']
SLICE_SOURCES = ['core/src/mindustry/game/EventType.java']
EXACT_EXPRS = ['public class EventType{', '    public static class TileOverlayChangeEvent{', '        public TileOverlayChangeEvent set(Tile tile, Floor previous, Floor overlay){', '            this.tile = tile;', '            this.previous = previous;', '            this.overlay = overlay;', '            return this;']
JAVA_METHOD = 'EventType.TileOverlayChangeEvent.set(Tile, Floor, Floor)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['EventType.TileOverlayChangeEvent.set(Tile, Floor, Floor) Windows Godot proof -- debt in GOAL.md section 5: the N2699 proof runs headless on Linux here and waits for a Windows Godot run.', 'EventType.TileOverlayChangeEvent.set(Tile, Floor, Floor) is CLEAN, verified at HEAD 09baf8ca: java_method `EventType.TileOverlayChangeEvent.set(Tile, Floor, Floor)` is 0-hit in the ledger (exact, shorthand and raw-type forms; inner-class form EventType.<Inner>.set(...) where applicable) and the decl+body pair is clean in ledger exact_exprs (generic lines shared with other methods, e.g. return this / this.tile = tile / current = null, and the class line are decl-share, not twins). The registry has 0 `source_event_type_tile_overlay_change_event_set_state` symbols before this slice. No twin-register needed.', 'Frame (C8-34 SLOT-A5): event Dictionary mutated in place and returned as itself (Java return this, identity pinned); fields are descriptor tokens stored by identity. The set method only assigns fields and returns this -- it does NOT fire any event, so it is not part of the event-bus exclusion.', 'The other twelve methods of the N2699 bundle (Maps.setShuffleMode(ShuffleMode); Maps.setMapProvider(MapProvider); Maps.setNextMapOverride(Map); Saves.resetSave(); ContentLoader.setCurrentMod(LoadedMod); ContentLoader.setTemporaryMapper(MappableContent[][]); EventType.BuildDamageEvent.set(Building, Bullet); EventType.TilePreChangeEvent.set(Tile); EventType.TileChangeEvent.set(Tile); EventType.TileFloorChangeEvent.set(Tile, Floor, Floor); EventType.BuildTeamChangeEvent.set(Team, Building); EventType.UnitDamageEvent.set(Unit, Bullet)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY EventType.TileOverlayChangeEvent.set(Tile, Floor, Floor).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2699.']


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
        'tile': a('Variant', '        public TileOverlayChangeEvent set(Tile tile, Floor previous, Floor overlay){', 'Tile descriptor token; may be null.'),
        'previous': a('Variant', '        public TileOverlayChangeEvent set(Tile tile, Floor previous, Floor overlay){', 'Floor descriptor token; may be null.'),
        'overlay': a('Variant', '        public TileOverlayChangeEvent set(Tile tile, Floor previous, Floor overlay){', 'Floor descriptor token; may be null.'),
        'event': a('Dictionary', '    public static class TileOverlayChangeEvent{', 'Event descriptor mutated in place; set returns this same descriptor.'),
    }
    method_outputs = {
        'event': a('Dictionary', '            return this;', 'The same event descriptor (Java return this), by identity.'),
        'tile': a('Variant', '            this.tile = tile;', 'Field tile after assignment, by identity.'),
        'previous': a('Variant', '            this.previous = previous;', 'Field previous after assignment, by identity.'),
        'overlay': a('Variant', '            this.overlay = overlay;', 'Field overlay after assignment, by identity.'),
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
        ('N2699', OWNER, 'source_event_type_tile_overlay_change_event_set', JAVA_FILE, 'mindustry.game.EventType.TileOverlayChangeEvent', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed EventType.TileOverlayChangeEvent.set(Tile, Floor, Floor) state from EventType.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed EventType.TileOverlayChangeEvent.set(Tile, Floor, Floor) state from EventType.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2699', {})
    source_symbols.upsert_source_slice(GODOT, 'N2699', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.game.EventType.TileOverlayChangeEvent'),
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
