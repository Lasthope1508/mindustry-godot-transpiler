"""Schematics.rotated(Schematic,boolean) register (N2883, C8-42 SLOT-C7 part 2, canonical-only).

Frame F6 approved 2026-12-21: GD receives the schematic descriptor (input presence, tmp identity, width, height, tile descriptors with block/offset/x/y/config_kind/config/rotation) plus the counter flag, and returns the rotated descriptor in Java order: direction sign(counter), target is the other tmp schematic, target tiles freed and cleared, tiles copied, point configs rotated around the origin via BuildPlan.pointConfig semantics (Point2, Point2[] and LogicBlock link positions; other configs and null-block non-point configs pass through), plans rotated around the integer center (width/2, height/2 truncating) with block offset and World.toTile rounding, short wrap on x/y, rotation Mathf.mod by 4, width/height swapped last. A null block throws NullPointerException after its config already rotated, leaving partial tiles and unswapped size; null input throws before freeAll. Schematics.rotate at N2826 ported only the chaining frame, not this body; no owned line is re-claimed (only generic closing braces were already exact_exprs elsewhere).
FREE-check at HEAD ceebbecc: java_method Schematics.rotated(Schematic,boolean) 0-hit (prefix Schematics.rotated( 0-hit; Schematics.rotate is the N2826 frame), decl+body pair unowned in exact_exprs, registry stem source_schematics_rotated_state and GD symbol 0-hit, planned files absent, N2883 free, ledger 2346 / registry 23333 before slice. Canonical-only: java_source is game/, no mirror contract touched. GD home SourceSchematicState after rotate (Java order).
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/Schematics.java'
PROOF = '/root/C08SchematicsRotatedProof'
OWNER = 'SourceSchematicState.source_schematics_rotated_state'
PREFIX = 'source_schematics_rotated_state'
TESTS = ['test_c08_schematics_rotated_registration', 'test_all_c08_schematics_rotated_input_evidence_is_exact', 'test_schematics_rotated_state', 'test_reference_graph_and_actual_c08_schematics_rotated']
SLICE_SOURCES = ['core/src/mindustry/game/Schematics.java']
EXACT_EXPRS = ['    private static Schematic rotated(Schematic input, boolean counter){', '        int direction = Mathf.sign(counter);', '        Schematic schem = input == tmpSchem ? tmpSchem2 : tmpSchem;', '        schem.width = input.width;', '        schem.height = input.height;', '        Pools.freeAll(schem.tiles);', '        schem.tiles.clear();', '        for(Stile tile : input.tiles){', '            schem.tiles.add(Pools.obtain(Stile.class, Stile::new).set(tile));', '        int ox = schem.width/2, oy = schem.height/2;', '        schem.tiles.each(req -> {', '            req.config = BuildPlan.pointConfig(req.block, req.config, p -> {', '                int cx = p.x, cy = p.y;', '                int lx = cx;', '                if(direction >= 0){', '                    cx = -cy;', '                    cy = lx;', '                    cx = cy;', '                    cy = -lx;', '                p.set(cx, cy);', '            //rotate actual plan, centered on its multiblock position', '            float wx = (req.x - ox) * tilesize + req.block.offset, wy = (req.y - oy) * tilesize + req.block.offset;', '            float x = wx;', '            if(direction >= 0){', '                wx = -wy;', '                wy = x;', '                wx = wy;', '                wy = -x;', '            req.x = (short)(World.toTile(wx - req.block.offset) + ox);', '            req.y = (short)(World.toTile(wy - req.block.offset) + oy);', '            req.rotation = (byte)Mathf.mod(req.rotation + direction, 4);', "        //assign flipped values, since it's rotated", '        schem.width = input.height;', '        schem.height = input.width;', '        return schem;']
JAVA_METHOD = 'Schematics.rotated(Schematic,boolean)'
JAVA_CLASS = 'mindustry.game.Schematics'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Schematics.rotated(Schematic,boolean) Windows Godot proof -- debt in GOAL.md section 5: the N2883 proof runs headless on Linux here and waits for a Windows Godot run.', 'Frame F6 approved 2026-12-21 (draft C8-42 SLOT-C7 part 2): schematic descriptor plus counter flag in, rotated descriptor out. BuildPlan.pointConfig semantics: Point2 and Point2[] configs are copied and rotated around the origin (counter (-y,x), clockwise (y,-x)); LogicBlock byte[] configs are handed as precomputed link positions and rotated the same way (compress/decompress stays in the frame; malformed logic data returns the original config in Java and is handed as a passthrough kind); base Block.pointConfig returns config unchanged, and a null block with a non-point config also passes through. Target schematic is tmpSchem2 only when input is tmpSchem, otherwise tmpSchem (input tmpSchem2 also yields tmpSchem); target tiles are freed and cleared before copying. Center ox/oy use truncating integer division; plan rotation uses tilesize 8 plus block offset (0 or 4 for even size), World.toTile is Math.round(coord/8), x/y wrap to short, rotation is Mathf.mod(rotation+direction,4) so -1 clockwise becomes 2. Width/height swap only after all tiles; a null block throws after its config rotated, keeping partial tiles and unswapped size; null input throws at input.width before freeAll. Schematics.rotate (N2826) ported only the chaining descriptor frame, not this body; only generic closing-brace lines were already exact_exprs of earlier slices and are not claimed here.', 'FREE-check at HEAD ceebbecc: java_method Schematics.rotated(Schematic,boolean) 0-hit, prefix Schematics.rotated( 0-hit, decl+body pair unowned, registry stem and GD symbol source_schematics_rotated_state 0-hit, planned files absent, N2883 free, ledger 2346 / registry 23333 before slice. Canonical-only (game/ source), mirror contracts untouched.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'input_present': a('bool', '        schem.width = input.width;', 'False models a null input schematic.'),
        'input_is_tmp': a('bool', '        Schematic schem = input == tmpSchem ? tmpSchem2 : tmpSchem;', 'True only when input is tmpSchem itself.'),
        'width': a('int', '        int ox = schem.width/2, oy = schem.height/2;', 'Input width; center uses truncating division.'),
        'height': a('int', '        schem.height = input.height;', 'Input height.'),
        'tiles': a('Array', '        for(Stile tile : input.tiles){', 'Tile descriptors: block, offset, x, y, config_kind, config, rotation.'),
        'counter': a('bool', '        int direction = Mathf.sign(counter);', 'True rotates counterclockwise, direction +1.'),
    }
    method_outputs = {
        'target': a('String', '        Pools.freeAll(schem.tiles);', 'tmpSchem2 when input is tmpSchem, else tmpSchem.'),
        'direction': a('int', '                if(direction >= 0){', 'Mathf.sign(counter): +1 or -1.'),
        'width': a('int', '        schem.width = input.height;', 'Swapped width, unswapped on throw.'),
        'height': a('int', '        schem.height = input.width;', 'Swapped height, unswapped on throw.'),
        'tiles': a('Array', '            schem.tiles.add(Pools.obtain(Stile.class, Stile::new).set(tile));', 'Copied tiles rotated in Java order, partial on throw.'),
        'ops': a('Array', '        schem.tiles.clear();', 'free_all then clear on the target, before copying.'),
        'error': a('Variant', '            req.rotation = (byte)Mathf.mod(req.rotation + direction, 4);', 'NullPointerException name or null.'),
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
        ('N2883', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2883', {})
    source_symbols.upsert_source_slice(GODOT, 'N2883', dict(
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
