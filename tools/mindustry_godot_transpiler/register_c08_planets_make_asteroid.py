"""Planets.makeAsteroid(String, Planet, Block, Block, int, float, int, float, Cons) (N2648, single).

Planets.makeAsteroid(String, Planet, Block, Block, int, float, int, float, Cons)
(core/src/mindustry/content/Planets.java) is the single method of N2648 (batch C8-34,
C8-29 SLOT-C1, Tier C, the Planets.makeAsteroid heavy single):
    private static Planet makeAsteroid(String name, Planet parent, Block base, Block tint, int seed, float tintThresh, int pieces, float scale, Cons<AsteroidGenerator> cgen){
        return new Planet(name, parent, 0.12f){{
            hasAtmosphere = false;
            updateLighting = false;
            sectors.add(new Sector(this, Ptile.empty));
            camRadius = 0.68f * scale;
            minZoom = 0.6f;
            drawOrbit = false;
            accessible = false;
            clipRadius = 2f;
            defaultEnv = Env.space;
            icon = "commandRally";
            generator = new AsteroidGenerator();
            cgen.get((AsteroidGenerator)generator);

            meshLoader = () -> {
                iconColor = tint.mapColor;
                Color tinted = tint.mapColor.cpy().a(1f - tint.mapColor.a);
                Seq<GenericMesh> meshes = new Seq<>();
                Color color = base.mapColor;
                Rand rand = new Rand(id + 2);

                meshes.add(new NoiseMesh(
                    this, seed, 2, radius, 2, 0.55f, 0.45f, 14f,
                    color, tinted, 3, 0.6f, 0.38f, tintThresh
                ));

                for(int j = 0; j < pieces; j++){
                    meshes.add(new MatMesh(
                        new NoiseMesh(this, seed + j + 1, 1, 0.022f + rand.random(0.039f) * scale, 2, 0.6f, 0.38f, 20f,
                        color, tinted, 3, 0.6f, 0.38f, tintThresh),
                        new Mat3D().setToTranslation(Tmp.v31.setToRandomDirection(rand).setLength(rand.random(0.44f, 1.4f) * scale)))
                    );
                }

                return new MultiMesh(meshes.toArray(GenericMesh.class));
            };
        }};
    }
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/content/Planets.java'
PROOF = '/root/C08PlanetsMakeAsteroidProof'
OWNER = 'SourceContentRegistryRuntimeState.source_planets_make_asteroid_state'
TESTS = ['test_c08_planets_make_asteroid_registration', 'test_all_c08_planets_make_asteroid_input_evidence_is_exact', 'test_planets_make_asteroid_state', 'test_reference_graph_and_actual_c08_planets_make_asteroid']
# The slice sources the N2648 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/content/Planets.java',
]
EXACT_EXPRS = ['    private static Planet makeAsteroid(String name, Planet parent, Block base, Block tint, int seed, float tintThresh, int pieces, float scale, Cons<AsteroidGenerator> cgen){', '        return new Planet(name, parent, 0.12f){{', '            hasAtmosphere = false;', '            camRadius = 0.68f * scale;', '            icon = "commandRally";', '            generator = new AsteroidGenerator();', '            meshLoader = () -> {', 'public class Planets{']
JAVA_METHOD = 'Planets.makeAsteroid(String, Planet, Block, Block, int, float, int, float, Cons)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = ['Planets.makeAsteroid(String, Planet, Block, Block, int, float, int, float, Cons) Windows Godot proof -- debt in GOAL.md section 5: the N2648 proof runs headless on Linux here and waits for a Windows Godot run.', 'Planets.makeAsteroid(String, Planet, Block, Block, int, float, int, float, Cons) is CLEAN, verified by the main thread (2026-12-09), no twin-register needed: java_method `Planets.makeAsteroid(String, Planet, Block, Block, int, float, int, float, Cons)` is 0-hit (whitespace-normalized), the decl+return pair is 0-hit in ledger exact_exprs, and the registry has 0 `source_planets_make_asteroid_state` symbols before this slice. No GD function computes this yet.', 'Frame deviation from the C8-28 draft signature (documented, main-thread decision): the draft omits the cgen effect, but `cgen.get((AsteroidGenerator)generator)` mutates the generator with call-site config (gier/notva/verilus set chances/min/max on AsteroidGenerator), so the frame carries it as precomputed `generator_config: Dictionary`, recorded verbatim under planet.generator.config. The Cons callback itself is NOT ported. Colors use schema type Variant (precedent: source_unit_type_shield_color_state / source_liquid_bar_color_state in the same GD file) while the GD params are typed Color.', 'meshLoader is a descriptor, not a build: GD records mesh_count = 1 + max(pieces, 0), the first NoiseMesh constructor args verbatim (seed, divisions 2, radius 0.12f, octaves 2, persistence 0.55f, scale 0.45f, mag 14f, coct 3, cper 0.6f, cscl 0.38f, cthresh tintThresh), and the per-piece NoiseMesh fixed args plus the random radius/translation ranges (0.022f + rand.random(0.039f) * scale; length rand.random(0.44f, 1.4f) * scale). The Rand(id + 2) draws are NOT reproduced -- the planet id is assigned by the content system, outside this frame. No mesh is constructed in GD.', 'The three makeAsteroid call sites (gier/notva/verilus, Planets.java:92-100/164-168) are data, not methods -- no separate port. The direct `new Planet(...)` construction of tantros (Planets.java:106+) is NOT in this slot.']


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
        'name': a('String', "String name", "The asteroid planet name (Planets.java:172)."),
        'parent_name': a('String', "Planet parent", "The parent planet name, precomputed (Planets.java:172)."),
        'base_name': a('String', "Block base", "The base block name, precomputed (Planets.java:172)."),
        'tint_name': a('String', "Block tint", "The tint block name, precomputed (Planets.java:172)."),
        'seed': a('int', "int seed", "The mesh/generator seed (Planets.java:172)."),
        'tint_thresh': a('float', "float tintThresh", "The NoiseMesh color threshold (Planets.java:172)."),
        'pieces': a('int', "int pieces", "The number of extra MatMesh pieces (Planets.java:172)."),
        'scale': a('float', "float scale", "The asteroid scale; camRadius is 0.68f * scale (Planets.java:172)."),
        'tint_color': a('Variant', "tint.mapColor", "The tint block mapColor, precomputed (Planets.java:186)."),
        'base_color': a('Variant', "base.mapColor", "The base block mapColor, precomputed (Planets.java:189)."),
        'generator_config': a('Dictionary', "cgen.get((AsteroidGenerator)generator);", "The post-cgen AsteroidGenerator config, precomputed -- the Cons callback effect carried as data (Planets.java:183).")
    }
    method_outputs = {
        'planet': a('Dictionary', "        return new Planet(name, parent, 0.12f){{", "The asteroid planet config dict: radius 0.12f plus the twelve init-block fields, generator descriptor and meshLoader descriptor (Planets.java:173-210).")
    }
    return method_inputs, method_outputs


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
    method_inputs, method_outputs = definitions()

    entries = [
        ('N2648', OWNER, 'source_planets_make_asteroid', JAVA_FILE, 'mindustry.content.Planets', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Planets.makeAsteroid() state from core/src/mindustry/content/Planets.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Planets.makeAsteroid() state from core/src/mindustry/content/Planets.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2648', {})
    source_symbols.upsert_source_slice(GODOT, 'N2648', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.content.Planets'),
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
