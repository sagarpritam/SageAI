"use client";

import { Sparkles, Check, Shield } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { useRouter } from "next/navigation";
import posthog from "posthog-js";
import {
  PLATFORM_VERSION,
  PLATFORM_WAVES_RANGE,
  PLATFORM_CAPABILITIES_COUNT,
  PLATFORM_DASHBOARD_MODULES_COUNT,
} from "@/lib/platform";

export default function PricingPage() {
  const router = useRouter();

  const handleCheckout = async (planName: string) => {
    posthog.capture('checkout_started', { tier: planName });
    try {
      // Call our Stripe checkout API proxy
      const res = await fetch(`/api/checkout?plan=${planName}`, { method: "POST" });
      
      if (res.status === 401) {
        router.push("/login?redirect=/pricing");
        return;
      }
      
      const { url } = await res.json();
      if (url) {
        window.location.href = url;
      }
    } catch (e: unknown) {
      console.error("Checkout failed", e);
    }
  };

  return (
    <div className="min-h-screen bg-black text-emerald-50 py-24 flex items-center justify-center">
      <div className="max-w-6xl mx-auto px-4 w-full">
        <div className="text-center mb-16 space-y-4">
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-500/10 border border-emerald-500/20 text-emerald-400 text-xs font-mono uppercase tracking-widest">
            <Shield className="w-3.5 h-3.5" />
            SageAI v{PLATFORM_VERSION} &bull; {PLATFORM_WAVES_RANGE} &bull; {PLATFORM_CAPABILITIES_COUNT} Capabilities
          </div>
          <h1 className="text-5xl font-black text-emerald-400 font-mono">Unlock Sovereign Mode</h1>
          <p className="text-zinc-400 max-w-2xl mx-auto">
            Scale from instant perimeter scans and PDF/SARIF exports to the full{" "}
            {PLATFORM_DASHBOARD_MODULES_COUNT}-studio Sovereign Defense Grid, 5-LLM Consensus,
            SagePatch AST Auto-Fix, and Post-Quantum Zero-Egress Enclaves.
          </p>
        </div>

        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-6 max-w-7xl mx-auto">
          {/* Community / Open Source Tier */}
          <Card className="bg-zinc-950 border-emerald-900/30">
            <CardContent className="p-7 flex flex-col h-full justify-between">
              <div>
                <h3 className="text-xl font-bold font-mono text-zinc-300 mb-2">Community</h3>
                <p className="text-3xl font-black mb-6">
                  $0<span className="text-sm font-normal text-zinc-500">/ month</span>
                </p>

                <ul className="space-y-3.5 mb-8 text-sm text-zinc-400">
                  <li className="flex items-center"><Check className="h-4 w-4 mr-2 shrink-0 text-emerald-500" /> Unlimited Public Repos</li>
                  <li className="flex items-center"><Check className="h-4 w-4 mr-2 shrink-0 text-emerald-500" /> 3 Perimeter Scans / month</li>
                  <li className="flex items-center"><Check className="h-4 w-4 mr-2 shrink-0 text-emerald-500" /> Embeddable Security Badge</li>
                  <li className="flex items-center"><Check className="h-4 w-4 mr-2 shrink-0 text-emerald-500" /> Public Share Reports &amp; JSON</li>
                </ul>
              </div>

              <Button onClick={() => router.push("/scan")} variant="outline" className="w-full border-zinc-700 text-zinc-300">
                Start Free Scan
              </Button>
            </CardContent>
          </Card>

          {/* Team / Growth Tier */}
          <Card className="bg-zinc-950 border-emerald-700/40">
            <CardContent className="p-7 flex flex-col h-full justify-between">
              <div>
                <h3 className="text-xl font-bold font-mono text-zinc-200 mb-2">Team</h3>
                <p className="text-3xl font-black mb-6">
                  $149<span className="text-sm font-normal text-zinc-500">/ month</span>
                </p>

                <ul className="space-y-3.5 mb-8 text-sm text-zinc-400">
                  <li className="flex items-center"><Check className="h-4 w-4 mr-2 shrink-0 text-emerald-500" /> Unlimited PR Security Gating</li>
                  <li className="flex items-center"><Check className="h-4 w-4 mr-2 shrink-0 text-emerald-500" /> 50 SagePatch Auto-PRs / month</li>
                  <li className="flex items-center"><Check className="h-4 w-4 mr-2 shrink-0 text-emerald-500" /> Slack, Jira &amp; Webhook Alerts</li>
                  <li className="flex items-center"><Check className="h-4 w-4 mr-2 shrink-0 text-emerald-500" /> PDF &amp; SARIF Report Exports</li>
                </ul>
              </div>

              <Button onClick={() => handleCheckout("team")} variant="outline" className="w-full border-emerald-600/60 text-emerald-300">
                Start Team Trial
              </Button>
            </CardContent>
          </Card>

          {/* Pro Tier */}
          <Card className="bg-emerald-900/10 border-emerald-500 shadow-[0_0_30px_rgba(16,185,129,0.1)] relative overflow-hidden">
            <div className="absolute top-0 right-0 bg-emerald-500 text-black text-xs font-bold px-3 py-1 font-mono">
              RECOMMENDED
            </div>
            <CardContent className="p-7 flex flex-col h-full justify-between">
              <div>
                <h3 className="text-xl font-bold font-mono text-emerald-400 mb-2 flex items-center">
                  <Sparkles className="h-4 w-4 mr-2" />
                  Pro
                </h3>
                <p className="text-3xl font-black mb-6 text-white">
                  $499<span className="text-sm font-normal text-emerald-500/80">/ month</span>
                </p>

                <ul className="space-y-3.5 mb-8 text-sm text-emerald-100">
                  <li className="flex items-center"><Check className="h-4 w-4 mr-2 shrink-0 text-emerald-400" /> 100 Scans &amp; 250 SagePatches / mo</li>
                  <li className="flex items-center"><Check className="h-4 w-4 mr-2 shrink-0 text-emerald-400" /> Continuous 12h ASM Asset Diffing</li>
                  <li className="flex items-center"><Check className="h-4 w-4 mr-2 shrink-0 text-emerald-400" /> SAST/DAST + Multi-AI Consensus</li>
                  <li className="flex items-center"><Check className="h-4 w-4 mr-2 shrink-0 text-emerald-400" /> SOC2 &amp; ISO27001 Exports</li>
                </ul>
              </div>

              <Button
                onClick={() => handleCheckout("pro")}
                className="w-full bg-emerald-500 hover:bg-emerald-400 text-black font-bold h-11"
              >
                Upgrade to Pro
              </Button>
            </CardContent>
          </Card>

          {/* Enterprise Tier */}
          <Card className="bg-zinc-950 border-emerald-900/30">
            <CardContent className="p-7 flex flex-col h-full justify-between">
              <div>
                <h3 className="text-xl font-bold font-mono text-zinc-300 mb-2">Enterprise</h3>
                <p className="text-3xl font-black mb-6">
                  $2,000<span className="text-sm font-normal text-zinc-500">/ month</span>
                </p>

                <ul className="space-y-3.5 mb-8 text-sm text-zinc-400">
                  <li className="flex items-center"><Check className="h-4 w-4 mr-2 shrink-0 text-emerald-500" /> Unlimited Scans, Users &amp; Auto-PRs</li>
                  <li className="flex items-center"><Check className="h-4 w-4 mr-2 shrink-0 text-emerald-500" /> SAML 2.0 SSO &amp; SCIM Provisioning</li>
                  <li className="flex items-center"><Check className="h-4 w-4 mr-2 shrink-0 text-emerald-500" /> BYOK Zero-Egress VPC Runner</li>
                  <li className="flex items-center"><Check className="h-4 w-4 mr-2 shrink-0 text-emerald-500" /> {PLATFORM_DASHBOARD_MODULES_COUNT} Studios ({PLATFORM_WAVES_RANGE}) &amp; SLA</li>
                </ul>
              </div>

              <Button onClick={() => handleCheckout("enterprise")} variant="outline" className="w-full border-zinc-700 text-zinc-300">
                Contact Sales
              </Button>
            </CardContent>
          </Card>
        </div>
      </div>
    </div>
  );
}
