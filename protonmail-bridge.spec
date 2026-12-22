%global             short_name protonmail
%global             full_name %{short_name}-bridge
%global             debug_package %{nil}

Name:               protonmail-bridge
Version:            3.27.3
Release:            1%{?dist}
Summary:            Proton Mail Bridge for Linux (aarch64)

License:            GPLv3
URL:                https://proton.me/mail/bridge
Source0:            https://github.com/ArchitektApx/proton-bridge-copr/releases/download/v3.27.3/protonmail-bridge-linux-arm64.tar.gz
Source1:            protonmail-bridge

ExclusiveArch:  aarch64

Requires:           dejavu-sans-fonts
Requires:           fontconfig
Requires:           glib2
Requires:           glibc
Requires:           libEGL
Requires:           libgcc
Requires:           libglvnd-glx
Requires:           libstdc++
Requires:           libsecret
Requires:           libxkbcommon-x11

Recommends:         (gnome-keyring if gnome-shell)

Requires(post):     gtk-update-icon-cache

%description
This is a package of the Proton Mail Bridge for aarch64. 
Proton Mail Bridge is a desktop application that runs in the background encrypting and decrypting messages as they enter and leave your computer.

Bugs related to Zen should be reported directly to the Zen Browser GitHub repo: 
<https://github.com/ProtonMail/proton-bridge>

Bugs related to this package should be reported at this Git project:
<https://github.com/ArchitektApx/proton-bridge-copr>

%prep
%setup -q -n %{short_name}

%install
%__rm -rf %{buildroot}

%__install -d %{buildroot}{/usr/lib/%{short_name}/bridge,%{_bindir},%{_datadir}/applications,%{_datadir}/icons/hicolor/scalable/apps,%{_datadir}/doc/%{short_name}/bridge}

%__install -D -m 0644 proton-bridge.desktop -t %{buildroot}%{_datadir}/applications
%__install -D -m 0644 logo.svg -t %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/%{short_name}-bridge.svg
%__install -D -m 0444 LICENSE -t %{buildroot}%{_datadir}/doc/%{short_name}/bridge
%__install -D -m 0444 Changelog.md -t %{buildroot}%{_datadir}/doc/%{short_name}/bridge
%__install -D -m 0755 %{SOURCE1} -t %{buildroot}%{_bindir}/%{full_name}

%__cp -r * %{buildroot}/usr/lib/%{short_name}/bridge

%post
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor

%files
%{_datadir}/applications/proton-bridge.desktop
%{_datadir}/icons/hicolor/scalable/apps/%{short_name}-bridge.svg
%{_datadir}/doc/%{short_name}/bridge
%{_bindir}/%{full_name}
/usr/lib/%{short_name}/bridge

%changelog
* Tue Dec 22 2026 ArchitektApx <architektapx@gehinors.ch> - 3.27.3
- Added
- BRIDGE-719: Added native TLS certificate installation support on Windows.
- BRIDGE-720: Added a desktop notification and in-app reminder for existing Windows users to install the Bridge certificate.

* Tue Nov 17 2026 ArchitektApx <architektapx@gehinors.ch> - 3.27.2
- Added
- BRIDGE-699: Added support for the oo7 keyring service.

* Fri Oct 09 2026 ArchitektApx <architektapx@gehinors.ch> - 3.27.1
- Fixed
- BRIDGE-644: Recover from corrupted sync state file; force file sync during write.

* Tue Sep 22 2026 ArchitektApx <architektapx@gehinors.ch> - 3.27.0
- Added
- Added the expected mock for properly reported errors from Gluon.
- BRIDGE-616: Maximum MIME structure depth added.
- Changed
- BRIDGE-622: Patch vulnerabilities August 2026.
- BRIDGE-619: Gluon's apply sentry reporting is gated behind a feature-flag.
- Separate context with timeout used in session.done() handler.
- External WKD keys are not used if they cant be imported.
- BRIDGE-621: Silence Vulnerabilities August 2026.
- Fixed
- BRIDGE-627: Return RFC3501 compliant response for body-fld-enc & body-fld-param.
- Fixed an E2E test case; expect human verification when signing in with wrong credentials.
- BRIDGE-614: Read onDiskLiteral in applyMessageUpdated before any DB transactions.
- Fixed a deadlock contention in collector_test.
- BRIDGE-618: UpdateRemoteMessageID used the correct SQL table.
- BRIDGE-615: RemoveMessagesFromMailbox uses proper chunked ids.

* Sun Sep 13 2026 ArchitektApx <architektapx@gehinors.ch> - 3.26.0
- Added
- BRIDGE-576: Added logging to current auth session ID.
- BRIDGE-568: Added meta+W shortcut to close the main window.
- BRIDGE-571: Added a marker for the initial eventID during sync.
- Changed
- BRIDGE-601: Calendar Event doesn't mutate a copy in go-proton-api.
- BRIDGE-602: Remove unused worker-pool implementation in go-proton-api.
- BRIDGE-603: Removed unused futures implementation in go-proton-api.
- BRIDGE-611: HV requests resolve to correct API environment.
- BRIDGE-587: Vulnerabilities Patched July 2026.
- BRIDGE-581: Replaced FILENAME_VARIABLE with OUTPUT_SCRIPT for bridge-gui.
- BRIDGE-574: Go Toolchain bump to 1.26.4.
- BRIDGE-577: Replaced gomock with uber-go/mock.
- BRIDGE-555: Go Toolchain bump to 1.26.3 & Vulnerabilities patched for June 2026.
- BRIDGE-582: Empty address list now returns nil instead of empty list per RFC 3501.
- BRIDGE-610: Literals are now structurally compared if byte-for-byte comparison fails.
- BRIDGE-558: Orphaned unencrypted vaults are now deleted once keychain access is gained.
- Fixed
- BRIDGE-612: Fixed a crash on macOS 27.
- BRIDGE-608: Fixed an issue with sync_test that doesn't panic. Proper event resolution for SyncFinished event in UserRefreshEvent test.
- BRIDGE-608: Fixed wait time for TestBridge_SendInvite test.
- BRIDGE-561: Fixed an issue where in-flight cancelled request caused a connection-down status.
- BRIDGE-563: Fixed an issue where cpu and memory where unbounded in the rfcparser for Gluon.

* Thu Jun 11 2026 ArchitektApx <architektapx@gehinors.ch> - 3.25.0
- Added
- BRIDGE-519: Include recipients address in an errormapped error.
- BRIDGE-547: Automatically retry failing tests on CI.
- BRIDGE-511: Include the full error-chain when an update fails to install.
- BRIDGE-139: New test that checks the validity of KB article URLs.
- BRIDGE-531: New modernize linter and CI go:fix piplines added.
- BRIDGE-559: NoSuchUser error gets mapped to a user friendly message.
- Changed
- BRIDGE-534: Usage of exp/maps replaced with maps from standard library.
- BRIDGE-526: Go toolchain bump to 1.26.2.
- BRIDGE-514: Map API validation errors to a more user-friendly error.
- BRIDGE-528: Removed old legacy versioner utility & legacy updater logic.
- BRIDGE-486: Removed stale feature flags.
- BRIDGE-483: Patch vulnerabilities for March 2026.
- BRIDGE-548: Modify message building MIME boundary generation logic (stochastic).
- Fixed
- BRIDGE-557: Change Local Cache uses QFileDialog instead of Qt.Quick Folder Dialog.
- BRIDGE-540: Runtime index out of bounds error during build stage.
- BRIDGE-515: Replace old go syntax using go:fix to match new go 1.26 syntax.
- BRIDGE-503: Dependencies update and updated deprecated functions.
- BRIDGE-512: Attachment filenames are sanitized in user debug mode.
- BRIDGE-415: Remove temporary directory after update installation on macOS.
- BRIDGE-499: Correct error value gets logged when building a RFC822 message.

* Wed Apr 29 2026 ArchitektApx <architektapx@gehinors.ch> - 3.24.2
- Changed
- BRIDGE-535: Use new base golang version based on Debian Bullseye.

* Tue Mar 24 2026 ArchitektApx <architektapx@gehinors.ch> - 3.23.1
- Fixed
- BRIDGE-488: Restore previous RemoveFromMailbox behavior (< 3.23.0). Drafts moved to trash should not be perma-deleted.

* Tue Feb 17 2026 ArchitektApx <architektapx@gehinors.ch> - 3.22.0
- Added
- BRIDGE-358: Hover tooltip for IMAP/SMTP settings clipboard UI actions.
- BRIDGE-356: Added support for unavailable keychain retries on Linux, such that we don't wipe the vault. Feature flag support before Bridge initialization. 
- BRIDGE-278: Rollout feature flag support.
- BRIDGE-151: Additional sentry reporting related to auto-update failures.
- BRIDGE-361: Debug information on the utilized keychain helper.
- BRIDGE-396: Observability caching and metrics for vault related issues.
- BRIDGE-449: Generic IMAP OK heartbeat for long lasting commands.

- Changed
- BRIDGE-374: Modified MBOX header sanitization logic, it now ensures that RFC822 headers are present before stripping content.
- BRIDGE-391: Simplified internal label conflict resolver.
- BRIDGE-409: Increased the import size limit to 55MB.
- BRIDGE-369: Bumped gopenpgp to v2.9.0. 
- BRIDGE-455: Bumped Go to 1.24.11.
- BRIDGE-424: FIDO2 support.

- Fixed
- BRIDGE-395: Don't store the last utilized keychain as the user preference on Windows & macOS.
- BRIDGE-387: Use the address gluon ID, instead of the address ID to fetch message counts.
- BRIDGE-394: Prevent the RFC822 parser from mutating the message literal.
- BRIDGE-355: Prevent Bridge from crashing when an unknown message charset is detected on Import.
- BRIDGE-447: Adjusted error message for message import size limitation.

* Sun Sep 14 2025 ArchitektApx <architektapx@gehinors.ch> - 3.21.2
- Fixed
- BRIDGE-406: Fixed faulty certificate chain validation logic. Made certificate pin checks exclusive to leaf certificates.

* Sun Sep 07 2025 ArchitektApx <architektapx@gehinors.ch> - 3.21.2
- Fixed
- BRIDGE-406: Fixed faulty certificate chain validation logic. Made certificate pin checks exclusive to leaf certificates.

* Fri Mar 07 2025 ArchitektApx <architektapx@gehinors.ch> - 3.18.0
- Changed
- BRIDGE-309: Revised update logic and structure.
- BRIDGE-154: Added access token to expiry refresh request.

* Thu Feb 20 2025 ArchitektApx <architektapx@gehinors.ch> - 3.17.0
- Added
- BRIDGE-271: Report version file check failure to Sentry.
- BRIDGE-247: Test: Automate Bridge 0% update rollout.
- BRIDGE-248: Test: Additional Bridge UI e2e automation tests.

- Changed
- BRIDGE-73: Update goopenpgp.
- BRIDGE-287: Update x/net and x/crypto dependencies.
- BRIDGE-303: Update govulncheck to latest release.
- BRIDGE-226: Bump Go version to 1.23.4.
- BRIDGE-288: Extension to synchronization update handler, observability tweaks and gluon update.

- Fixed
- BRIDGE-291: Use correct field for user plan type.
- BRIDGE-143: Add missing QML component attribute, cut/paste disabled on read-only text areas.

* Mon Feb 17 2025 ArchitektApx <architektapx@gehinors.ch> - 3.16.0
- Added
- BRIDGE-205: Add support for the IMAP AUTHENTICATE command.
- BRIDGE-268: Add kill switch feature flag for the IMAP AUTHENTICATE command.
- BRIDGE-261: Delete gluon data during user deletion.
- BRIDGE-246: Test: Add Settings Menu Bridge UI e2e automation tests.
- Changed
- BRIDGE-107: Improved human verification UX.
- BRIDGE-281: Disable keychain test on macOS.
- BRIDGE-266: Heartbeat telemetry update.
- BRIDGE-253: Removed unused telemetry (activation and troubleshooting).
- BRIDGE-252: Restored the -h shortcut for the CLI --help switch.
- BRIDGE-264: Ignore apple notes as UserAgent.
- Fixed
- BRIDGE-256: Fix reversed order of headers with multiple values.
- BRIDGE-258: Fixed issue with draft updates and sending during synchronization.

* Thu Dec 12 2024 ArchitektApx <architektapx@gehinors.ch> - 3.15.1
- Changed
- BRIDGE-281: Disable keychain test on macOS.

* Tue Nov 26 2024 ArchitektApx <architektapx@gehinors.ch> - 3.15.0
- Added
- BRIDGE-238: Added host information to sentry events; new sentry event for keychain issues.
- BRIDGE-236: Added SMTP observability metrics.
- BRIDGE-217: Added missing parameter to the CLI help command.
- BRIDGE-234: Add accessibility name in QML for UI automation.
- BRIDGE-232: Test: Add Home Menu Bridge UI e2e automation tests.
- BRIDGE-220: Test: Add Bridge E2E UI login/logout tests for Windows.
- Changed
- BRIDGE-228: Removed sentry events.
- BRIDGE-218: Observability adapter; gluon observability metrics and tests.
- BRIDGE-215: Tweak wording on macOS profile install page.
- BRIDGE-131: Test: Integration tests for messages from Proton <-> Gmail.
- BRIDGE-142: Bridge icon can be removed from the menu bar on macOS.
- Fixed
- BRIDGE-240: Fix for running against Qt 6.8 (contribution of GitHub user Cimbali).
- BRIDGE-231: Fix reversed header order in messages.
- BRIDGE-235: Fix compilation of Bridge GUI Tester on Windows.
- BRIDGE-120: Use appropriate address key when importing / saving draft.

* Wed Nov 20 2024 ArchitektApx <architektapx@gehinors.ch> - 3.14.0
- Changed
- BRIDGE-207: Failure to download or verify an update now fails silently.
- BRIDGE-204: Removed redundant Sentry events.
- BRIDGE-150: Observability service modification.
- BRIDGE-210: Reduced log level of cache events so they won't be printed to stdout.
- Fixed
- BRIDGE-106: Fixed import of multipart-related messages.
- BRIDGE-108: Fixed GetInitials when empty username is passed.

* Wed Nov 20 2024 ArchitektApx <architektapx@gehinors.ch> - 3.14.0
- Changed
- BRIDGE-207: Failure to download or verify an update now fails silently.
- BRIDGE-204: Removed redundant Sentry events.
- BRIDGE-150: Observability service modification.
- BRIDGE-210: Reduced log level of cache events so they won't be printed to stdout.
- Fixed
- BRIDGE-106: Fixed import of multipart-related messages.
- BRIDGE-108: Fixed GetInitials when empty username is passed.

* Tue Nov 19 2024 ArchitektApx <architektapx@gehinors.ch> - 3.13.0
- Inital arm64 build release
