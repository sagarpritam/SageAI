import { proxyWithFallback } from "@/lib/backend-proxy";

export async function POST(req: Request) {
  const body = (await req.json().catch(() => ({}))) as Record<string, unknown>;
  const hypothesis =
    typeof body.hypothesis === "string" && body.hypothesis.trim()
      ? body.hypothesis
      : "Living off the land";

  return proxyWithFallback(
    "/threat-hunting/forge-query",
    () => getFallbackQueryForge(hypothesis),
    { method: "POST", body, timeoutMs: 5000, req }
  );
}

function getFallbackQueryForge(hypothesis: string) {
  return {
    status: "success",
    queries: {
      hypothesis,
      synthesized_at: new Date().toISOString(),
      extracted_indicators: ["powershell", "certutil", "-enc", "c2_beacon"],
      sigma_yaml: `title: SageAI Autonomous Threat Hunt
id: sigma-8f12a03c
status: experimental
description: Proactive hunt rule from: "${hypothesis}"
logsource:
    category: process_creation
    product: windows
detection:
    selection:
        Image|endswith:
            - '\\powershell.exe'
            - '\\pwsh.exe'
        CommandLine|contains:
            - '-enc'
            - 'downloadstring'
    condition: selection
level: high
tags:
    - attack.execution
    - attack.t1059.001`,
      sentinel_kql: `DeviceProcessEvents
| where TimeGenerated >= ago(7d)
| where FileName in~ ("powershell.exe", "pwsh.exe")
| where ProcessCommandLine has_any ("-enc", "bypass", "invoke")
| project TimeGenerated, DeviceName, AccountName, FileName, ProcessCommandLine
| sort by TimeGenerated desc`,
      splunk_spl: `index=security sourcetype="XmlWinEventLog:Microsoft-Windows-Sysmon/Operational" EventCode=1
| search process_name="*powershell*" CommandLine="*-enc*"
| stats count earliest(_time) as first_seen latest(_time) as last_seen by host, user, process_name
| sort - count`,
      elastic_eql: `sequence by host.id with maxspan=5m
  [process where event.type == "start" and process.name in ("powershell.exe", "pwsh.exe") and process.command_line : "*-enc*"]
  [network where event.type == "start" and destination.ip != "127.0.0.1"]`,
      mitre_technique: "T1059.001 / T1071",
    },
  };
}

