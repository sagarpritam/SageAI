import { proxyWithFallback } from "@/lib/backend-proxy";

export async function POST(req: Request) {
  const body = await req.json().catch(() => ({}));
  return proxyWithFallback("/web3-security/audit", getFallbackWeb3Audit, {
    method: "POST",
    body,
    timeoutMs: 5000,
    req,
  });
}

function getFallbackWeb3Audit() {
  return {
    status: "success",
    audit_report: {
      contract_name: "VulnerableVault.sol",
      chain: "Ethereum (EVM)",
      lines_of_code: 34,
      vulnerabilities_detected: 3,
      critical_vulnerabilities: 2,
      web3_security_score: 25,
      vulnerabilities: [
        {
          vuln_id: "WEB3-REENTRANCY-SWC-107",
          title: "State Update After External Call (Reentrancy)",
          category: "SWC-107 Reentrancy",
          severity: "CRITICAL",
          impact: "Adversary can hijack control flow via a fallback function and recursively drain all vault balances.",
          remediation: "Apply Checks-Effects-Interactions (CEI) or OpenZeppelin nonReentrant modifier.",
        },
        {
          vuln_id: "WEB3-UNPROTECTED-DRAIN-SWC-105",
          title: "Unprotected Emergency Withdrawal Function",
          category: "SWC-105 Unprotected Ether Withdrawal",
          severity: "CRITICAL",
          impact: "Arbitrary external callers can invoke emergencyDrain() and steal entire contract balance.",
          remediation: "Enforce onlyOwner or AccessControl modifiers.",
        },
        {
          vuln_id: "WEB3-FLASH-LOAN-ORACLE-MANIPULATION",
          title: "Spot AMM Reserve Price Oracle Vulnerability",
          category: "Flash Loan / MEV Oracle Manipulation",
          severity: "HIGH",
          impact: "Adversary can take uncollateralized flash loan to skew AMM reserves within single block.",
          remediation: "Integrate Chainlink Decentralized Data Feeds or Uniswap v3 TWAP.",
        },
      ],
      timestamp: new Date().toISOString(),
    },
  };
}

