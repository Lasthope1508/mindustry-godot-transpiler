"""UnitType.createIcons(MultiPacker) (N2800, bundled).

UnitType.createIcons(MultiPacker) is one of the six Planet/UnitType
methods of N2800 (research C8-39 SLOT-B5, Tier B,
MIRROR -- the bundle java_source contains /type/
via Planet and UnitType).

Frame: entity/file descriptor frame confirmed by the main thread at numbering 2026-12-16 (research C8-39 SLOT-B5, precedent entity-descriptor N2782/N2783): Planet reloadMeshAsync/init/getData are descriptor ops in Java order (getData file lookup plus JsonIO callee-result only, no F2 body); UnitType spawn cons callback and segment chain are descriptor ops; createIcons packer/atlas/pixmap legs are descriptor ops with the tread frame pixel math computed in GD.

GD home: SourceUnitTypeState.gd. After estimateDps (1132) and before getBuildTime (1317) in Java order.
MIRROR: the bundle java_source contains /type/, so
after all six register scripts run, the merged
contract keyed by the '; '-joined godot_owner of
ALL bundle owners is created manually
(upsert_source_api_contract + shard rebuild, slices
shard before contracts shard) -- it does not
auto-generate from this script.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD 0ae338d0 (2026-12-16) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator, shorthand
and prefix forms checked; sibling spawn overloads
owned by N2783, reloadMeshAsync call-lines in
N2757/N2794 are not a decl+body pair), the
decl+body pair 0-hit in every slice's exact_exprs,
the registry has 0 `source_unit_type_create_icons_state` symbols, planned
files absent, and the GD symbol 0-hit before this
slice. Method 6 of the six N2800 bundled
methods.

Bundled-slice note: this script registers ONLY
UnitType.createIcons(MultiPacker). The other five methods of the bundle
have their own register scripts and merge into the
SAME N2800 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the
N1800/N2701 precedent); the merge is idempotent
and order preserving, so the scripts run in bundle
order and any single run leaves the entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/UnitType.java'
JAVA_CLASS = 'mindustry.type.UnitType'
PROOF = '/root/C08UnitTypeCreateIconsProof'
OWNER = 'SourceUnitTypeState.source_unit_type_create_icons_state'
PREFIX = 'source_unit_type_create_icons_state'
TESTS = ['test_c08_unit_type_create_icons_registration', 'test_all_c08_unit_type_create_icons_input_evidence_is_exact', 'test_unit_type_create_icons_state', 'test_reference_graph_and_actual_c08_unit_type_create_icons']
SLICE_SOURCES = ['core/src/mindustry/type/UnitType.java']
EXACT_EXPRS = ['    public void createIcons(MultiPacker packer){', '        super.createIcons(packer);', '        if(constructor == null) throw new IllegalArgumentException("No constructor set up for unit \'" + name + "\', add this argument to your units field: `constructor = UnitEntity::create`");', '        sample = constructor.get();', '        var toOutline = new Seq<TextureRegion>();', '        getRegionsToOutline(toOutline);', '        for(var region : toOutline){', '            if(region instanceof AtlasRegion atlas && !Core.atlas.has(atlas.name + "-outline")){', '                String regionName = atlas.name;', '                Pixmap outlined = Pixmaps.outline(packer.get(region), outlineColor, outlineRadius);', '                Drawf.checkBleed(outlined);', '                packer.add(PageType.main, regionName + "-outline", outlined);', '                outlined.dispose();', '            }', '        }', '        if(outlines){', '            Seq<TextureRegion> outlineSeq = Seq.with(region, jointRegion, footRegion, baseJointRegion, legRegion, treadRegion);', '            if(Core.atlas.has(name + "-leg-base")){', '                outlineSeq.add(legBaseRegion);', '            }', '            //note that mods with these regions already outlined will have *two* outlines made, which is... undesirable', '            for(var outlineTarget : outlineSeq){', '                if(!outlineTarget.found()) continue;', '                makeOutline(PageType.main, packer, outlineTarget, alwaysCreateOutline && region == outlineTarget, outlineColor, outlineRadius);', '            }', '            if(sample instanceof Crawlc){', '                for(int i = 0; i < segments; i++){', '                    makeOutline(packer, segmentRegions[i], name + "-segment-outline" + i, outlineColor, outlineRadius);', '                }', '            }', '            for(Weapon weapon : weapons){', '                if(!weapon.name.isEmpty() && (minfo.mod == null || weapon.name.startsWith(minfo.mod.name)) && (weapon.top || !packer.isOutlined(weapon.name) || weapon.parts.contains(p -> p.under))){', '                    makeOutline(PageType.main, packer, weapon.region, !weapon.top || weapon.parts.contains(p -> p.under), outlineColor, outlineRadius);', '                }', '            }', '        }', '        if(sample instanceof Tankc){', '            PixmapRegion pix = packer.get(treadRegion);', '            for(int r = 0; r < treadRects.length; r++){', '                Rect treadRect = treadRects[r];', '                //slice is always 1 pixel wide', '                Pixmap slice = pix.crop((int)(treadRect.x + pix.width/2f), (int)(treadRect.y + pix.height/2f), 1, (int)treadRect.height);', '                int frames = treadFrames;', '                for(int i = 0; i < frames; i++){', '                    int pullOffset = treadPullOffset;', '                    Pixmap frame = new Pixmap(slice.width, slice.height);', '                    for(int y = 0; y < slice.height; y++){', '                        int idx = y + i;', '                        if(idx >= slice.height){', '                            idx -= slice.height;', '                            idx += pullOffset;', '                            idx = Mathf.mod(idx, slice.height);', '                        }', '                        frame.setRaw(0, y, slice.getRaw(0, idx));', '                    }', '                    packer.add(PageType.main, name + "-treads" + r + "-" + i, frame);', '                    frame.dispose();', '                }', '                slice.dispose();', '            }', '        }', '    }']
JAVA_METHOD = 'UnitType.createIcons(MultiPacker)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['UnitType.createIcons(MultiPacker) Windows Godot proof -- debt in GOAL.md section 5: the N2800 proof runs headless on Linux here and waits for a Windows Godot run.', 'UnitType.createIcons(MultiPacker) is CLEAN, verified FREE-check 6 steps at HEAD 0ae338d0 (2026-12-16): java_method 0-hit (whitespace-normalized, `(` terminator, shorthand and prefix checked; sibling spawn overloads are owned by N2783, reloadMeshAsync call-lines in N2757/N2794 are not a decl+body pair), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_unit_type_create_icons_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame (research C8-39 SLOT-B5): Frame: entity/file descriptor frame confirmed by the main thread at numbering 2026-12-16 (research C8-39 SLOT-B5, precedent entity-descriptor N2782/N2783): Planet reloadMeshAsync/init/getData are descriptor ops in Java order (getData file lookup plus JsonIO callee-result only, no F2 body); UnitType spawn cons callback and segment chain are descriptor ops; createIcons packer/atlas/pixmap legs are descriptor ops with the tread frame pixel math computed in GD.', "Bundled-slice note: this script registers ONLY UnitType.createIcons(MultiPacker). The six methods of the N2800 bundle (Planet.reloadMeshAsync(); Planet.init(); Planet.getData(); UnitType.spawn(Team, float, float, float, Cons<Unit>); UnitType.spawn(Position, Team); UnitType.createIcons(MultiPacker)) have their own register scripts and merge into the SAME N2800 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2701 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", "GD home: SourceUnitTypeState.gd. After estimateDps (1132) and before getBuildTime (1317) in Java order. MIRROR: bundle java_source contains /type/ (Planet, UnitType); merged contract keyed by '; '-joined godot_owner of ALL bundle owners, created manually (upsert_source_api_contract + shard rebuild, slices before contracts).", 'UnitType.createIcons(MultiPacker) live side effects are descriptor ops only; no live entity/file/packer object is ported.']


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
        'type_desc': a('Dictionary', '        if(constructor == null) throw new IllegalArgumentException("No constructor set up for unit \'" + name + "\', add this argument to your units field: `constructor = UnitEntity::create`");', 'Type descriptor: name, constructor_present, outlines, outline flags/color/radius, leg-base, segments, mod name, sample kinds, tread rects/frames/pull offset/size.'),
        'packer': a('Variant', '        super.createIcons(packer);', 'MultiPacker identity forwarded to super and every packer leg.'),
        'sample': a('Variant', '        sample = constructor.get();', 'constructor.get() callee result assigned to sample.'),
        'to_outline': a('Array', '        getRegionsToOutline(toOutline);', 'getRegionsToOutline results: is_atlas, name, outline_exists per region.'),
        'outline_targets': a('Array', '            Seq<TextureRegion> outlineSeq = Seq.with(region, jointRegion, footRegion, baseJointRegion, legRegion, treadRegion);', 'The six outlineSeq regions: name, found, is_region identity flag.'),
        'leg_base_target': a('Variant', '                outlineSeq.add(legBaseRegion);', 'legBaseRegion descriptor appended only when the atlas has <name>-leg-base.'),
        'weapons': a('Array', '            for(Weapon weapon : weapons){', 'Weapon descriptors: name, top, outlined, parts_under, region_name.'),
        'tread_pixels': a('Array', '                Pixmap slice = pix.crop((int)(treadRect.x + pix.width/2f), (int)(treadRect.y + pix.height/2f), 1, (int)treadRect.height);', 'Tread pixmap raw pixels as rows for the 1-wide slice crop.'),
    }
    method_outputs = {
        'ops': a('Array', '        super.createIcons(packer);', 'Descriptor ops in Java order: super, constructor, outlines, weapons, treads.'),
        'throws': a('bool', '        if(constructor == null) throw new IllegalArgumentException("No constructor set up for unit \'" + name + "\', add this argument to your units field: `constructor = UnitEntity::create`");', 'True only for the null-constructor IllegalArgumentException.'),
        'message': a('Variant', '        if(constructor == null) throw new IllegalArgumentException("No constructor set up for unit \'" + name + "\', add this argument to your units field: `constructor = UnitEntity::create`");', 'Exact exception message or null.'),
        'sample': a('Variant', '        sample = constructor.get();', 'Sample identity after constructor.get(), null when it threw.'),
        'tread_frames': a('Array', '                    packer.add(PageType.main, name + "-treads" + r + "-" + i, frame);', 'Computed tread frame pixel columns in packer-add order.'),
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
        ('N2800', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2800', {})
    source_symbols.upsert_source_slice(GODOT, 'N2800', dict(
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
