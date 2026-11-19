with open('sage-web/tests/global-scale-syndicate.spec.ts', 'r', encoding='utf-8') as f:
    content = f.read()

# Contract Test 1
content = content.replace("expect(telemetry.code_distance).toBe(31);", "expect(telemetry.surface_code_distance).toBe(31);")
content = content.replace("expect(telemetry.logical_qubits_capacity).toBeGreaterThanOrEqual(10000000);", "expect(telemetry.logical_qubit_capacity).toBeGreaterThanOrEqual(10000000);")

# Contract Test 2
content = content.replace("expect(posture.b_critical_schwinger_field_tesla).toBeGreaterThanOrEqual(4.0e9);", "expect(posture.critical_schwinger_field_tesla).toBeGreaterThanOrEqual(4.0e9);")
content = content.replace("expect(posture.active_nodes).toBeGreaterThanOrEqual(4);", "expect(posture.active_cloak_nodes).toBeGreaterThanOrEqual(4);")

# Contract Test 3
content = content.replace("expect(summary.neutrino_temperature_kelvin).toBeGreaterThanOrEqual(1.9);", "expect(summary.relic_neutrino_temp_kelvin).toBeGreaterThanOrEqual(1.9);")
content = content.replace("expect(summary.total_liquidity_tvl_quadrillion_usd).toBeGreaterThanOrEqual(400.0);", "expect(summary.total_dex_liquidity_quadrillion_usd).toBeGreaterThanOrEqual(400.0);")
content = content.replace("expect(summary.active_pools).toBeGreaterThanOrEqual(4);", "expect(summary.active_arbitrage_pools).toBeGreaterThanOrEqual(4);")

with open('sage-web/tests/global-scale-syndicate.spec.ts', 'w', encoding='utf-8') as f:
    f.write(content)

with open(r'C:\Users\pc\Downloads\SageAI\sage-web\tests\global-scale-syndicate.spec.ts', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated both spec files with exact contract property names!")
