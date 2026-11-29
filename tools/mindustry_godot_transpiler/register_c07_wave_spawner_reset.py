"""Register WaveSpawner.reset() (N2499).

WaveSpawner.reset() (WaveSpawner.java:217-227) is one slice
(batch C8 slot 2):
    public void reset(){
        spawning = false;
        spawns.clear();

        for(Tile tile : world.tiles){
            if(tile.overlay() == Blocks.spawn){
                spawns.add(tile);
            }
        }
    }
`spawning` is the field `private boolean spawning = false;`
(WaveSpawner.java:27) and `spawns` is `private Seq<Tile>
spawns = new Seq<>(false);` (:26); both are private, so GD
takes the world tiles as the Array input and returns the
rebuilt state. `spawning = false;` is UNCONDITIONAL --
unlike isSpawning() (:213-215), which ANDs `!net.client()`;
no client condition is folded into reset, and the GD
signature takes no is_client input. `spawns.clear();` then
re-add means NO old spawn tile survives: the output is
built from world.tiles alone, so the function takes no
old-spawns input. `tile.overlay() == Blocks.spawn`
compares by overlay identity; Blocks.spawn is `new
SpawnBlock("spawn")` (Blocks.java:193), so GD compares the
tile dict's "overlay" name to "spawn" (precedent: content
modeled by name; Tile.overlay() itself is the N1803
bundle, not re-ported here). The Seq<Tile> order is the
world.tiles scan order, so the output keeps input order.
The WorldLoadEvent / TileOverlayChangeEvent call-sites
(:32/:34) are NOT in this slice -- they belong to the
event-bus wiring, a later slice. One GD function on the
existing file SourceWaveSpawnerState.gd (home of the
earlier WaveSpawner slices), placed right AFTER
source_wave_spawner_is_spawning_state because isSpawning()
(:213-215) comes right before reset() (:217-227) in
WaveSpawner.java (main-thread decision; the file does not
strictly follow Java order elsewhere). NOT a
twin-register: the distinctive body literals are 0-hit
in ledger exact_exprs (main-thread verified). One slice
source: WaveSpawner.java.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
WAVE_SPAWNER = 'core/src/mindustry/ai/WaveSpawner.java'
PROOF = '/root/C07WaveSpawnerResetProof'
RESET_OWNER = 'SourceWaveSpawnerState.source_wave_spawner_reset_state'
TESTS = ['test_c07_wave_spawner_reset_registration', 'test_all_c07_wave_spawner_reset_input_evidence_is_exact', 'test_wave_spawner_reset_state', 'test_reference_graph_and_actual_c07_wave_spawner_reset']
# The 1 slice source the N2499 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in this file.
SLICE_SOURCES = [
    'core/src/mindustry/ai/WaveSpawner.java',
]
EXACT_EXPRS = [
    '    public void reset(){',
    '        spawning = false;',
    '        spawns.clear();',
    '        for(Tile tile : world.tiles){',
    '            if(tile.overlay() == Blocks.spawn){',
    '                spawns.add(tile);',
]
JAVA_METHOD = 'WaveSpawner.reset()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'WaveSpawner.spawnEnemies() / spawnUnit() / doShockwave() / eachGroundSpawn() / eachFlyerSpawn() (WaveSpawner.java:62-110, 121-199) are NOT in this slice: reset only rebuilds the spawns list from the world-tiles scan; the spawn iterators and wave execution belong to later slices.',
    'The WorldLoadEvent (WaveSpawner.java:32, `Events.on(WorldLoadEvent.class, e -> reset());`) and TileOverlayChangeEvent (:34-36) call-sites that invoke reset() / remove spawn tiles are event-bus wiring, NOT in this slice.',
    '`spawning = false;` (WaveSpawner.java:218) is UNCONDITIONAL: unlike isSpawning() (:213-215), which ANDs `!net.client()`, reset takes no client condition -- do not fold net.client() into this slice.',
    '`Tile.overlay()` (N1803 bundle) and `Blocks.spawn` identity are NOT re-ported here: GD compares the tile dict\'s "overlay" name to "spawn" (Blocks.java:193, `spawn = new SpawnBlock("spawn")`); the live overlay resolution belongs to N1803.',
    'WaveSpawner.reset() Windows Godot proof -- debt in GOAL.md section 5: the N2499 proof runs headless on Linux here and waits for a Windows Godot run.',
]


def definitions():
    def a(typ, expr, rule, source=WAVE_SPAWNER, **extra):
        return backed(typ, source, expr, rule, **extra)

    reset_inputs = {
        'world_tiles': a('Array', '        for(Tile tile : world.tiles){', 'The full world tile list being scanned (WaveSpawner.java:221, `for(Tile tile : world.tiles){`): an Array of tile Dictionaries, each with an "overlay" name (String, or null/missing when the tile has no overlay) -- the scan visits every tile in world.tiles order, and only tiles whose overlay is Blocks.spawn are kept.'),
    }
    reset_outputs = {
        'spawning': a('bool', '        spawning = false;', 'The WaveSpawner field `private boolean spawning = false;` (WaveSpawner.java:27) after reset (WaveSpawner.java:218, `spawning = false;`): always false, UNCONDITIONALLY -- unlike isSpawning() (:213-215), which ANDs `!net.client()`; no client condition is folded into reset.'),
        'spawns': a('Array', '                spawns.add(tile);', 'The rebuilt spawns list (WaveSpawner.java:223, `spawns.add(tile);`): the tiles from world.tiles whose overlay is Blocks.spawn, in scan order -- `spawns.clear();` (:219) first discards every old spawn tile, so no tile outside world.tiles (and no old spawn) can appear here.'),
    }
    return reset_inputs, reset_outputs


def verify():
    """Check every EXACT_EXPRS line and every input/output
    java_expr appears verbatim in its upstream source, without
    touching any SSOT JSON. Exit 0 when all are present."""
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
    reset_inputs, reset_outputs = definitions()

    entries = [
        ('N2499', RESET_OWNER, 'source_wave_spawner_reset_state', WAVE_SPAWNER, 'mindustry.ai.WaveSpawner', JAVA_METHOD, reset_inputs, reset_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed WaveSpawner.reset() state from WaveSpawner.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed WaveSpawner.reset() state from WaveSpawner.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2499'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2499', dict(status='done', java_source=WAVE_SPAWNER, java_class='mindustry.ai.WaveSpawner', java_method=JAVA_METHOD, godot_owner=RESET_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2499'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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
