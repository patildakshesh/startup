# Windows 11 pilot

Use the x64 release on a test PC with Python 3.12. Keep the website on your own computer. The server and client are separate programs.

## Phase 5 • Upgrading from Phase 4

1. Keep the previous folder as a backup. Stop monitoring, close the old client and press Ctrl+C in the server window. Keep the current Ollama installation.
2. Extract the entire ZIP into a separate directory. Before starting the new server, open import-phase-4.cmd in the new cyber-saas folder. Pick the old Phase 4 cyber-saas folder with .env and nightwatch.db. The importer checks a SQLite backup and clears web sessions and unused pairing codes in the new copy. If it fails, keep the original folder untouched.
3. After “Import complete” open start-windows.cmd in the new folder. Sign in and confirm that the workspace, paired device and incident history are present.
4. Close any old Windows client. Open **dist/NightwatchClient.exe from Phase 5**. The title must say Phase 5. This portable copy reads the same encrypted pairing. The old Start menu shortcut still points to Phase 4 unless you reinstall the updated client. Do not bypass security warnings. Keep using the web console if Windows blocks the unsigned program.

### Optional live defense

Use one authorized test PC. Keep Defender enabled. The app does not request administrator rights. Windows can refuse the scan command because of permissions or endpoint policy. A refusal is visible in Live monitoring. Keep protections on and do not elevate the pilot.

1. If the workspace is Starter, sign into Administrator access with your private ADMIN_TOKEN. In All workspaces open your own company, then Plans & Compliance. Select Growth. Pilot pricing is illustrative and does not charge you. Sign out and return to your company account.
2. In Policy & Audit choose autonomous and save. This changes simulation behavior for other incidents. To keep automatic local explanations, leave the separate Incidents Queue setting on.
3. In the Phase 5 client paired to http://127.0.0.1:3000, select Start with defense. Review the notice. Standard Start monitoring remains read-only. In Live monitoring select Arm next to the intended PC. No approval prompt appears per incident. Keep the server and client running. Windows Defender decides which remediation is appropriate under its own policies.
4. Safe check: start a normal quick scan in Windows Security. Look for 1000 and 1001 in the event feed. No intervention should appear. A canary test should also leave the defense history unchanged. Do not use malware or turn off protection for testing.

New Defender events 1116, 1118 and 1119 can pause that device's Nightwatch file submissions for 10 minutes. This does not disable the network, block other applications or prevent other routes from uploading data. The client may also launch a Microsoft Defender quick scan, limited to one request per workspace every 30 minutes. In Live monitoring check Response history. An unconfirmed request has no receipt. A started command may remain there if the client closes before reporting. A failed command can indicate a nonzero Defender exit or a launch problem. A finished command does not prove remediation. Check Protection history on the PC. A follow-up requires the same detection ID and device.

### Pause and rollback

Disarm and release stops future requests and clears this PC's hold. The kill switch disarms the workspace, releases holds and pauses automatic investigations. It cannot recall a request already issued, stop a running Windows scan or undo changes Defender made. The client learns about releases on its next successful report. Stop monitoring ends the local session. An outstanding hold can run to expiry if you stop the client first.

If the update causes unexpected activity or missing history, use the kill switch, stop the new client and server, and restart the untouched Phase 4 copy with its original client. Keep the new folder private. Changes since import stay in that copy.

## First launch (new installation only)

Stop any previous Nightwatch server with Ctrl+C. Extract the entire ZIP to a new folder. Open start-windows.cmd to install the Python packages and start the local website. The first run needs internet access to download packages. Keep the server window open. If the browser does not open, visit http://127.0.0.1:3000 in Edge or Chrome.

The launcher creates fresh credentials and a new database in this folder. Keep the previous project folder for your previous data. Never share .env, the database, activation codes or access tokens. Do not run the server directly from the ZIP.

Choose Create workspace for a new organization. Use a unique test password of at least 12 characters. No email is sent. This is a local account and there is no password reset. Administrator access in the page footer accepts ADMIN_TOKEN from this copy's .env. The administrator can view all workspaces. Only use non-sensitive sample data in this pilot.

## Optional Windows client

The release includes an unsigned experimental Windows program. Do not bypass Windows security warnings. If Windows blocks the program, keep using the website. The web console works on its own.

With the server running, open Devices. The portable executable is in dist. The optional install-client.cmd copies it to your local Programs folder and adds a Start menu shortcut after confirmation. Neither installs a service. The installer and graphical window still require testing on Windows 11.

To pair, generate a code for a named PC, enter the displayed server address in Nightwatch Client and paste the code. The code expires in ten minutes and works once. Refresh the device list to check the connection. The sample local address works only on the PC hosting the website.

To review a sample log, paste the local file path and select Review file. Confirm only if you intend to submit the full file contents and name. The client checks in once per minute while open. Closing it ends check-ins. The optional Phase 5 mode can request a quick scan as described above. This pilot does not continuously monitor files or replace antivirus.

## Removal

Revoke the device from the website, choose Forget pairing in the client and close it. If installed, delete the Nightwatch Client shortcut in your Start menu and the Nightwatch folder under %LOCALAPPDATA%\Programs. Encrypted pairing data lives in %LOCALAPPDATA%\Nightwatch\device.bin. If the device is inaccessible, revoke it from the website.

Stop the website using Ctrl+C in its window. Keep the extracted folder to retain local data. To restart later, open start-windows.cmd again.

## Phase 1 • Live monitoring

This build adds an optional read-only Microsoft Defender event feed. Use the upgrade instructions above to preserve an existing workspace.

Use start-windows.cmd and sign in. Open Devices. Use the new dist/NightwatchClient.exe on the same PC, or run the updated installer after closing the old client. Both are unsigned. Do not bypass Windows warnings. Existing paired PCs use the existing encrypted pairing when the database and credentials were transferred. Otherwise create a new pairing code and connect the client.

Choose Start monitoring only on an authorized PC. Review the consent dialog. No file names, paths, usernames, threat text or file contents are sent by automatic monitoring. It reports event IDs, record numbers, timestamps, hashed Defender detection IDs when available, memory load and uptime. The separate manual file review still sends the selected file after confirmation.

In the dashboard open Live monitoring. Expect an active sensor after the first successful report. To verify with a harmless event on a PC running Microsoft Defender Antivirus, open Windows Security, Virus & threat protection and select Quick scan. Check for 1000 (scan started) and eventually 1001 (scan finished). No malware sample is needed. A quiet log can be normal. If unavailable, check that Defender is present and the signed-in user has read access to its Operational log. Do not turn off protection or change security permissions to run the pilot.

Stop monitoring halts automatic reports and sends a final status with uptime and memory use. Closing the app ends monitoring. If the server misses reports for more than a minute it marks the sensor stale. The emergency kill switch pauses simulated responses and stops automatic investigations. Revoke a paired device to reject further reports.

Monitoring requires the running client and server. Continue to use your existing security tools.
