"""BeControl.showUpdateDialog() register (N2910, C8-48 SLOT-X1, canonical-only).

Presentation-descriptor frame (main-thread confirmed, N2827/N2828 precedent; dialog/exec/System.exit/save/kick are ops descriptors, proof runs nothing real): no update returns with checkUpdates untouched; non-headless clears checkUpdates before the bundle format and confirm (either throw propagates with the flag already false), ignore only clears it again; the ok callback computes the client jar and restart dest, creates the dialog, submits download, then adds bar/cancel, clears fill-parent and shows, with any Exception in that whole setup caught and shown (download already submitted for after-download throws); bar text is bundle updating at length 0 else truncating integer MB math on unclamped float32 progress; done execs the restart args (Mac inserts -XstartOnFirstThread second) and exits 0, an IOException is shown without exit, and a non-IO exec throw routes through the download error callback hiding the dialog first; headless logs the build, auto-downloads to the server sibling jar only under Config.autoUpdate, clears checkUpdates synchronously after submission or a swallowed setup throw, logs size via arc Strings.fixed truncation, and its done post saves (Saving/Autosaved logs around it), kicks, sleeps 500, copies over the source, deletes the download and exits 2. FREE-check at HEAD 1ea46fad: java_method exact/prefix 0-hit for BeControl.showUpdateDialog() and BeControl.download( (siblings active/isUpdateAvailable N2630, init/checkUpdate N2909, different names -- no twin, no shorthand-credit), characteristic body literals 0-hit in exact_exprs except owned generic lines not re-claimed (if(!headless){ N2775; mainExecutor.submit(() -> { N2770/N2800; try/catch/brace/});/}else{/e.printStackTrace(); generic), registry stem boundary and GD symbol 0-hit, planned files absent, N2910 free in ledger/GOAL/registry/git log, ledger 2373 / registry 24137 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/BeControl.java'
PROOF = '/root/C08BeControlShowUpdateDialogProof'
OWNER = 'SourceNetState.source_be_control_show_update_dialog_state'
PREFIX = 'source_be_control_show_update_dialog_state'
TESTS = ['test_c08_be_control_show_update_dialog_registration', 'test_all_c08_be_control_show_update_dialog_input_evidence_is_exact', 'test_be_control_show_update_dialog_state', 'test_reference_graph_and_actual_c08_be_control_show_update_dialog']
SLICE_SOURCES = ['core/src/mindustry/net/BeControl.java']
EXACT_EXPRS = ['    public void showUpdateDialog(){', '        if(!updateAvailable) return;', '            checkUpdates = false;', '            ui.showCustomConfirm(Core.bundle.format("be.update", "") + " " + updateBuild, "@be.update.confirm", "@ok", "@be.ignore", () -> {', '                    boolean[] cancel = {false};', '                    float[] progress = {0};', '                    int[] length = {0};', '                    Fi file = bebuildDirectory.child("client-be-" + updateBuild + ".jar");', '                    Fi fileDest = OS.hasProp("becopy") ?', '                        Fi.get(OS.prop("becopy")) :', '                        Fi.get(BeControl.class.getProtectionDomain().getCodeSource().getLocation().toURI().getPath());', '                    BaseDialog dialog = new BaseDialog("@be.updating");', '                    download(updateUrl, file, i -> length[0] = i, v -> progress[0] = v, () -> cancel[0], () -> {', '                            Runtime.getRuntime().exec(OS.isMac ?', '                                new String[]{javaPath, "-XstartOnFirstThread", "-DlastBuild=" + Version.build, "-Dberestart", "-Dbecopy=" + fileDest.absolutePath(), "-jar", file.absolutePath()} :', '                                new String[]{javaPath, "-DlastBuild=" + Version.build, "-Dberestart", "-Dbecopy=" + fileDest.absolutePath(), "-jar", file.absolutePath()}', '                            System.exit(0);', '                            ui.showException(e);', '                        dialog.hide();', '                        ui.showException(e);', '                    dialog.cont.add(new Bar(() -> length[0] == 0 ? Core.bundle.get("be.updating") : (int)(progress[0] * length[0]) / 1024/ 1024 + "/" + length[0]/1024/1024 + " MB", () -> Pal.accent, () -> progress[0])).width(400f).height(70f);', '                    dialog.buttons.button("@cancel", Icon.cancel, () -> {', '                        cancel[0] = true;', '                    dialog.setFillParent(false);', '                    dialog.show();', '                    ui.showException(e);', '            }, () -> checkUpdates = false);', '            Log.info("&lcA new update is available: &lyBleeding Edge build @", updateBuild);', '            if(Config.autoUpdate.bool()){', '                Log.info("&lcAuto-downloading next version...");', '                    Fi source = Fi.get(BeControl.class.getProtectionDomain().getCodeSource().getLocation().toURI().getPath());', '                    Fi dest = source.sibling("server-be-" + updateBuild + ".jar");', '                    download(updateUrl, dest,', '                    len -> Core.app.post(() -> Log.info("&ly| Size: @ MB.", Strings.fixed((float)len / 1024 / 1024, 2))),', '                    progress -> {},', '                    () -> false,', '                    () -> Core.app.post(() -> {', '                        Log.info("&lcSaving...");', '                        SaveIO.save(saveDirectory.child("autosavebe." + saveExtension));', '                        Log.info("&lcAutosaved.");', '                        netServer.kickAll(KickReason.serverRestarting);', '                        Threads.sleep(500);', '                        Log.info("&lcVersion downloaded, exiting. Note that if you are not using a auto-restart script, the server will not restart automatically.");', '                        dest.copyTo(source);', '                        dest.delete();', '                        System.exit(2); //this will cause a restart if using the script', '                    Throwable::printStackTrace);']
JAVA_METHOD = 'BeControl.showUpdateDialog()'
JAVA_CLASS = 'mindustry.net.BeControl'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['BeControl.showUpdateDialog() Windows Godot proof -- debt in GOAL.md section 5: the N2910 proof runs headless on Linux here and waits for a Windows Godot run.', 'Presentation-descriptor frame: confirm_outcome/download_outcome/cancel_clicked select callback firings in canonical order (real async interleaving of length/progress/cancel/done is not modeled); bundle texts are callee results; ok_setup_error_stage models an Exception at file_dest/dialog_create/download_call/after_download inside the ok try; exec_error_is_io splits the IOException catch from a non-IO throw that the download catch routes to the error callback; headless_done_error_stage models save/kick/copy throws inside the done post. Owned generic lines not re-claimed: if(!headless){ (N2775), try/catch/brace/});/}else{/e.printStackTrace(); generic.', 'Deviation from draft risk note: the headless done post logs Saving... before SaveIO.save and Autosaved. after it, and the non-headless ok callback wraps file/dest/dialog/download/bar/show in catch (Exception) -> showException; both pinned from upstream BeControl.java:96-173.', 'FREE-check at HEAD 1ea46fad: java_method exact/prefix 0-hit for BeControl.showUpdateDialog() and BeControl.download( (siblings active/isUpdateAvailable N2630, init/checkUpdate N2909, different names -- no twin, no shorthand-credit), characteristic body literals 0-hit in exact_exprs except owned generic lines not re-claimed (if(!headless){ N2775; mainExecutor.submit(() -> { N2770/N2800; try/catch/brace/});/}else{/e.printStackTrace(); generic), registry stem boundary and GD symbol 0-hit, planned files absent, N2910 free in ledger/GOAL/registry/git log, ledger 2373 / registry 24137 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'update_available': a('bool', '        if(!updateAvailable) return;', 'Field gate: false returns immediately, checkUpdates untouched, no log or dialog.'),
        'check_updates': a('bool', '            checkUpdates = false;', 'Prior checkUpdates field; set false before the confirm non-headless, at the end of the headless leg, untouched on early return.'),
        'headless': a('bool', '        if(!headless){', 'Selects the confirm-dialog leg versus the log/auto-download leg.'),
        'update_build': a('int', 'Core.bundle.format("be.update", "") + " " + updateBuild', 'Build appended to the confirm text and embedded in client-be/server-be jar names and the headless log.'),
        'update_url': a('Variant', '                    download(updateUrl, file,', 'Download URL handed to download() in both legs; null is passed through to the download descriptor.'),
        'bundle_be_update_text': a('String', 'Core.bundle.format("be.update", "")', 'Core.bundle.format be.update result with the empty-string argument, before the build suffix is appended.'),
        'bundle_be_updating_text': a('String', 'Core.bundle.get("be.updating")', 'Bar text while length is still 0; also the dialog title key is the literal @be.updating.'),
        'bundle_format_error': a('Variant', 'Core.bundle.format("be.update", "")', 'Throwable name from the bundle format, or null; checkUpdates is already false and it propagates.'),
        'confirm_throw_error': a('Variant', 'ui.showCustomConfirm(', 'Throwable name from showCustomConfirm itself, or null; checkUpdates is already false and it propagates.'),
        'confirm_outcome': a('String', '"@be.update.confirm", "@ok", "@be.ignore"', 'Which confirm callback fires: pending, ok, or ignore (ignore only re-sets checkUpdates false).'),
        'bebuild_directory': a('String', 'bebuildDirectory.child("client-be-" + updateBuild + ".jar")', 'bebuildDirectory path; the ok leg downloads into its client-be-<build>.jar child.'),
        'becopy_present': a('bool', 'OS.hasProp("becopy")', 'Whether the becopy property is set; selects fileDest source in the ok leg.'),
        'becopy_path': a('Variant', 'Fi.get(OS.prop("becopy"))', 'becopy property path used as fileDest when present.'),
        'code_source_path': a('Variant', 'BeControl.class.getProtectionDomain().getCodeSource().getLocation().toURI().getPath()', 'Code-source jar path used as fileDest when becopy is absent.'),
        'ok_setup_error_stage': a('String', '                try{', 'Ok-callback throw stage: empty, file_dest, dialog_create, download_call, or after_download; all caught as Exception.'),
        'ok_setup_error': a('Variant', '                }catch(Exception e){', 'Exception name thrown at the ok setup stage, or null; caught and shown via showException.'),
        'download_outcome': a('String', 'download(updateUrl, dest,', 'Async download callback outcome: pending, done, or error.'),
        'download_error': a('Variant', '                    }, e -> {', 'Throwable delivered to the download error callback; non-headless hides the dialog then shows it, headless prints its stack trace.'),
        'download_length_value': a('Variant', 'i -> length[0] = i', 'Length callback value (length[0] non-headless, len headless), or null when the callback never fired; 0 default drives the bar text.'),
        'progress_value': a('float', 'v -> progress[0] = v', 'Progress callback value progress[0]; feeds the bar fraction and the MB text without clamping.'),
        'cancel_clicked': a('bool', '                    dialog.buttons.button("@cancel", Icon.cancel, () -> {', 'Whether the cancel button callback fires after the dialog shows: sets cancel true then hides.'),
        'is_mac': a('bool', 'Runtime.getRuntime().exec(OS.isMac ?', 'Only Mac prepends -XstartOnFirstThread to the exec arguments.'),
        'java_path': a('String', 'new String[]{javaPath, "-XstartOnFirstThread"', 'javaPath executable, first exec argument in both variants.'),
        'version_build': a('int', '"-DlastBuild=" + Version.build', 'Version.build embedded as -DlastBuild in the exec arguments.'),
        'exec_error': a('Variant', '                        }catch(IOException e){', 'Throwable name from Runtime.exec in the done callback, or null.'),
        'exec_error_is_io': a('bool', '                        }catch(IOException e){', 'True when the exec throw is an IOException (caught, showException, no exit); false propagates to the download catch, which hides the dialog and shows it.'),
        'auto_update': a('bool', '            if(Config.autoUpdate.bool()){', 'Headless only: Config.autoUpdate gate for downloading without a prompt.'),
        'source_path': a('Variant', '                    Fi source = Fi.get(BeControl.class.getProtectionDomain().getCodeSource().getLocation().toURI().getPath());', 'Headless code-source jar path; dest is its server-be-<build>.jar sibling and copyTo replaces it.'),
        'save_directory': a('String', 'SaveIO.save(saveDirectory.child("autosavebe." + saveExtension))', 'saveDirectory path for the headless autosave child.'),
        'save_extension': a('String', '"autosavebe." + saveExtension', 'saveExtension appended after autosavebe. in the headless save path.'),
        'headless_setup_error': a('Variant', '                }catch(Exception e){', 'Exception name from headless setup (source/dest/download call), or null; swallowed with printStackTrace, checkUpdates still set false.'),
        'headless_done_error_stage': a('String', '                    () -> Core.app.post(() -> {', 'Headless done-post throw stage: empty, save, kick, or copy; later steps including exit are skipped.'),
        'headless_done_error': a('Variant', '                        SaveIO.save(saveDirectory.child("autosavebe." + saveExtension));', 'Throwable name thrown at the headless done stage, or null; propagates out of the post.'),
    }
    method_outputs = {
        'ops': a('Array', '            ui.showCustomConfirm(Core.bundle.format("be.update", "") + " " + updateBuild, "@be.update.confirm", "@ok", "@be.ignore", () -> {', 'Ordered descriptor ops for the leg taken, including callback and post ordering.'),
        'early_return': a('bool', '        if(!updateAvailable) return;', 'True when updateAvailable was false: no ops, checkUpdates untouched.'),
        'check_updates': a('bool', '            checkUpdates = false;', 'checkUpdates after: false on every non-early leg, prior value on early return.'),
        'confirm_shown': a('bool', 'ui.showCustomConfirm(', 'Whether showCustomConfirm was reached without bundle/confirm throw.'),
        'confirm_text': a('Variant', 'Core.bundle.format("be.update", "") + " " + updateBuild', 'Confirm text: bundle format result plus space plus updateBuild; null headless/early/bundle throw.'),
        'confirm_title': a('Variant', '"@be.update.confirm"', 'Confirm title key passed to showCustomConfirm, or null when never reached.'),
        'confirm_ok_text': a('Variant', '"@ok"', 'Confirm ok button key, or null when never reached.'),
        'confirm_ignore_text': a('Variant', '"@be.ignore"', 'Confirm ignore button key; its callback only re-sets checkUpdates false.'),
        'file_path': a('Variant', '                    Fi file = bebuildDirectory.child("client-be-" + updateBuild + ".jar");', 'Ok-leg download dest bebuildDirectory/client-be-<build>.jar, or null when never computed.'),
        'file_dest': a('Variant', '                    Fi fileDest = OS.hasProp("becopy") ?', 'Ok-leg restart dest: becopy path when present else code-source path; null when its computation threw.'),
        'dialog_created': a('bool', '                    BaseDialog dialog = new BaseDialog("@be.updating");', 'Whether the BaseDialog was created before the download call.'),
        'download_submitted': a('bool', '                    download(updateUrl, file,', 'Whether download() was called (it submits async); after_download setup throws keep this true.'),
        'download_url': a('Variant', '                    download(updateUrl, dest,', 'URL passed to download(), or null when never submitted.'),
        'download_dest': a('Variant', '                    Fi dest = source.sibling("server-be-" + updateBuild + ".jar");', 'Dest passed to download(): client jar non-headless, server sibling headless, null when never submitted.'),
        'bar_text': a('Variant', 'dialog.cont.add(new Bar(() -> length[0] == 0 ? Core.bundle.get("be.updating") : (int)(progress[0] * length[0]) / 1024/ 1024 + "/" + length[0]/1024/1024 + " MB"', 'Bar text: bundle updating while length 0, else truncating integer MB math on both sides, unclamped progress.'),
        'bar_color': a('Variant', '() -> Pal.accent', 'Bar color supplier Pal.accent, or null when the bar was never added.'),
        'bar_width': a('Variant', ').width(400f).height(70f);', 'Bar width 400f when added, else null.'),
        'bar_height': a('Variant', ').width(400f).height(70f);', 'Bar height 70f when added, else null.'),
        'bar_progress': a('Variant', '() -> progress[0])).width(400f)', 'Bar fraction supplier value progress[0], or null when never added.'),
        'cancel_button_text': a('Variant', 'dialog.buttons.button("@cancel", Icon.cancel, () -> {', 'Cancel button text key @cancel when added, else null.'),
        'cancel_button_size': a('Variant', '                    }).size(210f, 64f);', 'Cancel button size [210, 64] when added, else null.'),
        'dialog_fill_parent': a('Variant', '                    dialog.setFillParent(false);', 'setFillParent argument false, applied after the download call and before show; null when never reached.'),
        'dialog_shown': a('bool', '                    dialog.show();', 'Whether dialog.show() ran, after download submission.'),
        'dialog_hidden': a('bool', '                        dialog.hide();', 'Whether dialog.hide() ran via cancel, error callback, or non-IO exec throw routing.'),
        'cancel_flag': a('bool', '                        cancel[0] = true;', 'Cancel array flag after the cancel button callback; false otherwise.'),
        'length_value': a('int', '                    int[] length = {0};', 'length[0] after callbacks: download_length_value or the 0 default; headless echoes the fired length or 0.'),
        'progress_value': a('float', '                    float[] progress = {0};', 'progress[0] after callbacks; headless progress callback is a no-op so this stays the input descriptor value.'),
        'exec_args': a('Variant', '                                new String[]{javaPath, "-DlastBuild=" + Version.build, "-Dberestart", "-Dbecopy=" + fileDest.absolutePath(), "-jar", file.absolutePath()}', 'Exec argument array built in the done callback (Mac inserts -XstartOnFirstThread second), or null.'),
        'exit_code': a('Variant', '                            System.exit(0);', 'System.exit code reached: 0 non-headless done, 2 headless done, null otherwise.'),
        'show_exception_error': a('Variant', '                            ui.showException(e);', 'Last throwable shown via ui.showException (setup catch, exec IOException, error callback), or null.'),
        'print_stack_trace_error': a('Variant', '                    Throwable::printStackTrace);', 'Headless throwable printed via printStackTrace (setup catch or download error), or null.'),
        'headless_dest': a('Variant', '                    Fi dest = source.sibling("server-be-" + updateBuild + ".jar");', 'Headless sibling dest server-be-<build>.jar next to source, or null.'),
        'size_log_text': a('Variant', 'Strings.fixed((float)len / 1024 / 1024, 2)', 'Headless length log size: arc Strings.fixed truncates toward zero with a 0.0001 epsilon, negative lengths keep the sign.'),
        'save_path': a('Variant', '                        SaveIO.save(saveDirectory.child("autosavebe." + saveExtension));', 'Headless autosave path saveDirectory/autosavebe.<saveExtension> when the done post reached save, else null.'),
        'error': a('Variant', '            ui.showCustomConfirm(Core.bundle.format("be.update", "") + " " + updateBuild, "@be.update.confirm", "@ok", "@be.ignore", () -> {', 'Throwable propagating out (bundle format, confirm call, or headless done-post stage), or null; caught legs report via show_exception_error/print_stack_trace_error.'),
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
        ('N2910', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2910', {})
    source_symbols.upsert_source_slice(GODOT, 'N2910', dict(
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
