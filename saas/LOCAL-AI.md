# Phase 4 • Automatic local investigation

This pilot has no paid provider, billing key, cloud inference route, automatic downloads or remote fallback. The model runs on the computer hosting the Nightwatch API. Keep the server on your own PC. The feature uses CPU, RAM, disk space, electricity and internet data for setup. If data is metered, wait for an unmetered connection. The evidence and checklist work without the model.

## Update the Windows pilot

See [WINDOWS.md](WINDOWS.md) for Phase 5 migration, the optional live response and rollback. Local investigation works independently of live defense.

## Enable automatic investigations

If Phase 3 already produced a local AI interpretation, use your existing Ollama and Qwen installation. Open Incidents Queue and select Enable local AI. This applies to everyone in your workspace. Keep the server and Ollama running. To receive Defender reports, reopen your paired client and start monitoring.

To test safely, go to Deception Grid, add a canary named Pilot Test and select Trip canary once. This creates a real incident in your pilot history. Open Incidents Queue. Look for AI report ready, then click Investigate. Check the AI interpretation against the evidence. If you see Evidence only, open the incident for the reason. You can use Explain with local AI to try again. Approval only simulates an alert.

The server saves the local draft in your private database. Use Turn off and cancel reviews to stop new automatic work. The kill switch pauses new reviews and cancels any queued reviews. A local model request already in progress can finish, but the server discards its result. Completed reports remain available. Neither control turns off Microsoft Defender.

## Try the evidence report

Open Incidents Queue and select Investigate on an incident. If the queue is empty, use a safe AI Scanner example. Investigate opens the saved review if available, otherwise it shows recorded facts and their limitations. Save report downloads a plain-text file. Keep reports private. The status is a snapshot and can change after downloading.

## Optional model on Windows

1. Check Settings → System → About → Installed RAM. A machine with 8 GB or more and several GB free on disk is a practical starting point. Performance depends on other programs. If resources are tight, stay with evidence only.
2. Install Ollama from https://ollama.com/download/windows on the same computer as the server. No subscription, cloud sign-in or API key is required for this model. Leave the local port private. Use a trusted, locally controlled installation. To disable Ollama cloud features, set OLLAMA_NO_CLOUD to 1 as a Windows user environment variable and quit and restart Ollama.
3. In a new PowerShell window run the following one-time download. This is about 1 GB in addition to Ollama itself.

```powershell
ollama pull qwen2.5:1.5b
```

4. In Nightwatch, click Investigate and then Explain with local AI. The first request can take a minute. A successful report says “Local AI · qwen2.5:1.5b”. If it says “Evidence only”, there was no usable LLM answer. The latest model tag must match the verified digest in analyst.py. If that tag changes, keep using evidence only until a reviewed release supports it. Do not bypass the check.
5. Compare the draft with the recorded evidence. A model can make mistakes. It has no tools, authority to approve actions or ability to change the device. Treat any suggested action outside the curated checklist as untrusted.

For Docker deployments the local address points to the container itself. This release only supports inference when the runtime is on the same loopback interface. The default Docker image can still produce evidence-only reports.
