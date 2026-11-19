with open('sage-web/tests/global-scale-syndicate.spec.ts', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Braid
content = content.replace("expect(brdData.braid_id).toContain('BRAID-');", "expect(brdData.operation_id).toContain('BRAID-');")
content = content.replace("expect(brdData.status).toContain('COMPLETED');", "expect(brdData.status).toContain('BRAIDED');")

# 2. Modulate
content = content.replace("expect(modData.modulation_id).toContain('MOD-VBSC-');", "expect(modData.event_id).toContain('VBCL-MOD-');")
content = content.replace("expect(modData.status).toContain('ACTIVE');", "expect(modData.status).toContain('MODULATED');")

# 3. Arbitrage
content = content.replace("expect(arbData.settlement_id).toContain('ARB-CNB-');", "expect(arbData.tx_id).toContain('CNBD-ARB-');")
content = content.replace("expect(arbData.status).toContain('SETTLED');", "expect(arbData.status).toContain('SETTLED');")

with open('sage-web/tests/global-scale-syndicate.spec.ts', 'w', encoding='utf-8') as f:
    f.write(content)

with open(r'C:\Users\pc\Downloads\SageAI\sage-web\tests\global-scale-syndicate.spec.ts', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated spec with exact POST response keys!")
