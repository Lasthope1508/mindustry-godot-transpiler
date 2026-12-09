"""Register MapIO.colorFor(Block, Block, Block, Team) (N2655, bundled).

MapIO.colorFor(Block, Block, Block, Team) (MapIO.java:208-213) is one
of the four bundled io misc decodes of
N2655 (batch C8-35 SLOT-B4, Tier B):
    public static int colorFor(Block wall, Block floor, Block overlay, Team team){
        if(wall.synthetic()){
            return team.color.rgba();
        }
        return (((Floor)overlay).wallOre ? overlay.mapColor : wall.solid ? wall.mapColor : !overlay.useColor ? floor.mapColor : overlay.mapColor).rgba();
    }
on `public class MapIO` (MapIO.java:21). Frame:
every block property the ternary chain reads is
precomputed -- the wall synthetic flag, the team
color rgba, the overlay wallOre/useColor flags
and map color, the wall solid flag and map color,
the floor map color. GD only applies the Java
ternary chain (right-associative) to those
precomputed rgba ints; no live Block/Team is read.
The overlay is a Floor in Java (cast), so wallOre
and useColor are Floor fields. GD home:
SourceTypeIOState.gd, the io home (canonical-only --
MapIO lives in io/, nothing mirrors into the
type JSONs).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD 781ff6e4 (2026-12-09)
that the java_method is 0-hit in the ledger
(whitespace-normalized, `(` terminator),
the decl+return pair is 0-hit in every slice's
exact_exprs, the registry has 0
`source_map_io_color_for_state`
symbols and the GD symbol is 0-hit before this
slice.

Bundled-slice note: this script registers ONLY
MapIO.colorFor(Block, Block, Block, Team). The other three methods
of the bundle have their own register scripts and
merge into the SAME N2655 ledger entry
(combined java_method / godot_owner /
runtime_proof joined with "; ", the
N1800/N2585 precedent); the merge is idempotent
and order preserving, so the scripts run in
bundle order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/MapIO.java'
PROOF = '/root/C08MapIOColorForProof'
OWNER = 'SourceTypeIOState.source_map_io_color_for_state'
TESTS = ['test_c08_map_io_color_for_registration', 'test_all_c08_map_io_color_for_input_evidence_is_exact', 'test_map_io_color_for_state', 'test_reference_graph_and_actual_c08_map_io_color_for']
# The slice sources the N2655 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/io/MapIO.java',
]
DECL = '    public static int colorFor(Block wall, Block floor, Block overlay, Team team){'
FORMULA = '        return (((Floor)overlay).wallOre ? overlay.mapColor : wall.solid ? wall.mapColor : !overlay.useColor ? floor.mapColor : overlay.mapColor).rgba();'
EXACT_EXPRS = ['    public static int colorFor(Block wall, Block floor, Block overlay, Team team){', '        if(wall.synthetic()){', '            return team.color.rgba();', '        return (((Floor)overlay).wallOre ? overlay.mapColor : wall.solid ? wall.mapColor : !overlay.useColor ? floor.mapColor : overlay.mapColor).rgba();', 'public class MapIO{']
JAVA_METHOD = 'MapIO.colorFor(Block, Block, Block, Team)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'MapIO.colorFor(Block, Block, Block, Team) Windows Godot proof -- debt in GOAL.md section 5: the N2655 proof runs headless on Linux here and waits for a Windows Godot run.',
    'MapIO.colorFor(Block, Block, Block, Team) is CLEAN, verified by the main thread (2026-12-09, HEAD 781ff6e4): java_method 0-hit (whitespace-normalized, `(` terminator), the decl+return pair 0-hit in ledger exact_exprs, the registry has 0 `source_map_io_color_for_state` symbols before this slice, and the GD symbol is 0-hit. No twin-register needed.',
    'Frame (C8-30 SLOT-B4): The frame supplies every block property the ternary chain reads, precomputed: wall_synthetic, team_color_rgba, overlay_wall_ore, overlay_map_color, wall_solid, wall_map_color, overlay_use_color, floor_map_color (all rgba values are packed ints, already .rgba() -- GD never calls .rgba() itself). GD applies the Java ternary chain right-associatively.',
    'Bundled-slice note: this script registers ONLY MapIO.colorFor(Block, Block, Block, Team). The other three io misc decodes of the N2655 bundle have their own register scripts and merge into the SAME N2655 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'GD home note: this is the first MapIO function in the io home SourceTypeIOState.gd (no SourceMapIOState.gd exists); it sits after the last TypeIO function (UnitBox) at the end of the file. The rgba ints are 32-bit signed Java ints; GD int is 64-bit, so no wrap is applied.',
]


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
        'wall_synthetic': a('bool', FORMULA, 'wall.synthetic() (MapIO.java:209): when true the team color wins outright.'),
        'team_color_rgba': a('int', FORMULA, 'team.color.rgba() (MapIO.java:210): the packed rgba int returned for a synthetic wall.'),
        'overlay_wall_ore': a('bool', FORMULA, '((Floor)overlay).wallOre (MapIO.java:212): when true the overlay map color wins.'),
        'overlay_map_color': a('int', FORMULA, 'overlay.mapColor.rgba() (MapIO.java:212): the packed rgba int of the overlay map color.'),
        'wall_solid': a('bool', FORMULA, 'wall.solid (MapIO.java:212): when true (and no wall ore) the wall map color wins.'),
        'wall_map_color': a('int', FORMULA, 'wall.mapColor.rgba() (MapIO.java:212): the packed rgba int of the wall map color.'),
        'overlay_use_color': a('bool', FORMULA, 'overlay.useColor (MapIO.java:212): when false (and no wall ore, no solid wall) the floor map color wins.'),
        'floor_map_color': a('int', FORMULA, 'floor.mapColor.rgba() (MapIO.java:212): the packed rgba int of the floor map color.')
    }
    method_outputs = {
        'color': a('int', FORMULA, 'The picked map color rgba int (MapIO.java:209-212): team color for a synthetic wall, else the ternary-chain pick.')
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
        ('N2655', OWNER, 'source_map_io_color_for_state', JAVA_FILE, 'mindustry.io.MapIO', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed MapIO.colorFor(Block, Block, Block, Team) state from MapIO.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed MapIO.colorFor(Block, Block, Block, Team) state from MapIO.java.'))
        all_names.extend(names)

    # The N2655 ledger entry is shared by the four bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2655', {})
    source_symbols.upsert_source_slice(GODOT, 'N2655', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.io.MapIO'),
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
