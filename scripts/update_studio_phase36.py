import os

STUDIO_PATH = os.path.join("sage-web", "src", "components", "GlobalScaleSyndicateStudio.tsx")

with open(STUDIO_PATH, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Interfaces
INTERFACE_ANCHOR = """interface WormholeStabilizationReceipt {
  success: boolean;
  stabilization_id: string;
  gate_id: string;
  gate_name: string;
  endpoint_coordinates: string;
  throat_radius_m: number;
  exotic_mass_injected_kg: number;
  cauchy_stability_pct: number;
  transit_capacity_megatons_sec: number;
  chronology_protection_status: string;
  timestamp: string;
  status: string;
}"""

NEW_INTERFACES = """interface WormholeStabilizationReceipt {
  success: boolean;
  stabilization_id: string;
  gate_id: string;
  gate_name: string;
  endpoint_coordinates: string;
  throat_radius_m: number;
  exotic_mass_injected_kg: number;
  cauchy_stability_pct: number;
  transit_capacity_megatons_sec: number;
  chronology_protection_status: string;
  timestamp: string;
  status: string;
}

// Directive 104: Matrioshka Brain Nested Circumsolar Computational Dyson Swarm
interface MatrioshkaTelemetry {
  brain_id: string;
  status: string;
  architecture: string;
  total_computational_capacity_flops: number;
  optical_quantum_cores: number;
  landauer_energy_efficiency_pct: number;
  nested_thermodynamic_delta_kelvin: number;
  planetary_simulations_active: number;
  active_optical_interconnect_petabits: number;
  last_computation_dispatch_timestamp: string;
}

interface MatrioshkaShell {
  shell_id: string;
  name: string;
  radius_au: number;
  operating_temp_kelvin: number;
  computational_capacity_flops: number;
  cooling_gradient_kelvin: number;
  status: string;
}

interface MatrioshkaDispatchReceipt {
  success: boolean;
  dispatch_id: string;
  shell_id: string;
  shell_name: string;
  operating_temp_kelvin: number;
  flops_allocated_yotta: number;
  landauer_efficiency_pct: number;
  optical_qubits_engaged: number;
  thermal_dissipation_megawatts: number;
  simulation_convergence_fidelity_pct: number;
  timestamp: string;
  status: string;
}

// Directive 105: Milky Way Galactic Arm Photonic QKD Soliton Repeater Network
interface GalacticQKDPosture {
  constellation_system_id: string;
  status: string;
  repeater_topology: string;
  arm_coverage_range_lightyears: number;
  bell_state_fidelity_pct: number;
  quantum_key_distribution_rate_gbps: number;
  active_stellar_sectors: number;
  eavesdropping_qber_threshold_pct: number;
  total_distributed_keys: number;
  last_key_distribution_timestamp: string;
}

interface GalacticConstellation {
  constellation_id: string;
  name: string;
  sector: string;
  span_lightyears: number;
  repeater_nodes: number;
  qber_pct: number;
  status: string;
}

interface GalacticKeyDistributionReceipt {
  success: boolean;
  distribution_id: string;
  constellation_id: string;
  constellation_name: string;
  target_sector: string;
  keys_distributed: number;
  qber_pct: number;
  bell_fidelity_pct: number;
  eavesdropping_detected: boolean;
  key_exchange_cipher: string;
  timestamp: string;
  status: string;
}

// Directive 106: Kardashev Type-II Interstellar Carbon & Entropy Offset DAO (S-DAO)
interface EntropyDAOSummary {
  dao_system_id: string;
  status: string;
  treaty_framework: string;
  underwritten_offset_collateral_usd: number;
  neutralized_thermal_waste_petawatts: number;
  daily_entropy_cleared_terajoules: number;
  molecular_cloud_carbon_sequestration_gt: number;
  active_participating_sovereign_daos: number;
  entropy_debit_credit_ratio: number;
  last_entropy_retirement_timestamp: string;
}

interface EntropySinkVault {
  vault_id: string;
  name: string;
  location: string;
  capacity_petajoules: number;
  price_per_petajoule_usd: number;
  cooling_efficiency_pct: number;
  status: string;
}

interface EntropyRetirementReceipt {
  success: boolean;
  retirement_id: string;
  vault_id: string;
  vault_name: string;
  entropy_retired_petajoules: number;
  settlement_usd: number;
  offset_certificate_id: string;
  carbon_equivalent_sequestration_megatons: number;
  timestamp: string;
  status: string;
}"""

assert INTERFACE_ANCHOR in content, "INTERFACE_ANCHOR not found"
content = content.replace(INTERFACE_ANCHOR, NEW_INTERFACES, 1)
print("Added Phase XXXVI interfaces.")

# 2. activeTab union
TAB_ANCHOR = '| "macro_wormhole_transit_perimeter"'
NEW_TABS = '| "macro_wormhole_transit_perimeter"\n    | "matrioshka_brain_computation_mesh"\n    | "galactic_arm_qkd_repeater_constellation"\n    | "interstellar_carbon_credit_dao"'

assert TAB_ANCHOR in content, "TAB_ANCHOR not found"
content = content.replace(TAB_ANCHOR, NEW_TABS, 1)
print("Extended activeTab union.")

# 3. States
STATE_ANCHOR = "  const [wormholeReceipt, setWormholeReceipt] = useState<WormholeStabilizationReceipt | null>(null);"
NEW_STATES = """  const [wormholeReceipt, setWormholeReceipt] = useState<WormholeStabilizationReceipt | null>(null);

  // Tab 104: Matrioshka Brain States
  const [matrioshkaTelemetry, setMatrioshkaTelemetry] = useState<MatrioshkaTelemetry | null>(null);
  const [matrioshkaShells, setMatrioshkaShells] = useState<MatrioshkaShell[]>([]);
  const [dispatchingMatrioshkaCompute, setDispatchingMatrioshkaCompute] = useState<boolean>(false);
  const [matrioshkaReceipt, setMatrioshkaReceipt] = useState<MatrioshkaDispatchReceipt | null>(null);

  // Tab 105: Galactic QKD Repeater States
  const [galacticQKDPosture, setGalacticQKDPosture] = useState<GalacticQKDPosture | null>(null);
  const [galacticQKDConstellations, setGalacticQKDConstellations] = useState<GalacticConstellation[]>([]);
  const [distributingGalacticKeys, setDistributingGalacticKeys] = useState<boolean>(false);
  const [galacticQKDReceipt, setGalacticQKDReceipt] = useState<GalacticKeyDistributionReceipt | null>(null);

  // Tab 106: Interstellar Entropy DAO States
  const [entropyDAOSummary, setEntropyDAOSummary] = useState<EntropyDAOSummary | null>(null);
  const [entropyDAOVaults, setEntropyDAOVaults] = useState<EntropySinkVault[]>([]);
  const [retiringEntropyOffset, setRetiringEntropyOffset] = useState<boolean>(false);
  const [entropyDAOReceipt, setEntropyDAOReceipt] = useState<EntropyRetirementReceipt | null>(null);"""

assert STATE_ANCHOR in content, "STATE_ANCHOR not found"
content = content.replace(STATE_ANCHOR, NEW_STATES, 1)
print("Added Phase XXXVI states.")

# 4. Fetch in fetchPanopticon
FETCH_PROMISE_ANCHOR = """        whPosRes, whGatRes,
      ] = await Promise.all(["""

NEW_FETCH_PROMISE = """        whPosRes, whGatRes,
        matTelRes, matShlRes,
        gqkdPosRes, gqkdCstRes,
        edaoSumRes, edaoVltRes,
      ] = await Promise.all(["""

FETCH_URL_ANCHOR = """        fetch("/api/security/wormhole-transit/posture"),
        fetch("/api/security/wormhole-transit/gates"),
      ]);"""

NEW_FETCH_URLS = """        fetch("/api/security/wormhole-transit/posture"),
        fetch("/api/security/wormhole-transit/gates"),
        fetch("/api/infrastructure/matrioshka-brain/telemetry"),
        fetch("/api/infrastructure/matrioshka-brain/shells"),
        fetch("/api/security/galactic-qkd/posture"),
        fetch("/api/security/galactic-qkd/constellations"),
        fetch("/api/finance/interstellar-entropy-dao/summary"),
        fetch("/api/finance/interstellar-entropy-dao/vaults"),
      ]);"""

FETCH_SETTER_ANCHOR = """      if (whGatRes && whGatRes.ok) {
        const data: WormholeGate[] = await whGatRes.json();
        setWormholeGates(data);
      }"""

NEW_FETCH_SETTERS = """      if (whGatRes && whGatRes.ok) {
        const data: WormholeGate[] = await whGatRes.json();
        setWormholeGates(data);
      }
      if (matTelRes && matTelRes.ok) {
        const data: MatrioshkaTelemetry = await matTelRes.json();
        setMatrioshkaTelemetry(data);
      }
      if (matShlRes && matShlRes.ok) {
        const data: MatrioshkaShell[] = await matShlRes.json();
        setMatrioshkaShells(data);
      }
      if (gqkdPosRes && gqkdPosRes.ok) {
        const data: GalacticQKDPosture = await gqkdPosRes.json();
        setGalacticQKDPosture(data);
      }
      if (gqkdCstRes && gqkdCstRes.ok) {
        const data: GalacticConstellation[] = await gqkdCstRes.json();
        setGalacticQKDConstellations(data);
      }
      if (edaoSumRes && edaoSumRes.ok) {
        const data: EntropyDAOSummary = await edaoSumRes.json();
        setEntropyDAOSummary(data);
      }
      if (edaoVltRes && edaoVltRes.ok) {
        const data: EntropySinkVault[] = await edaoVltRes.json();
        setEntropyDAOVaults(data);
      }"""

assert FETCH_PROMISE_ANCHOR in content, "FETCH_PROMISE_ANCHOR not found"
assert FETCH_URL_ANCHOR in content, "FETCH_URL_ANCHOR not found"
assert FETCH_SETTER_ANCHOR in content, "FETCH_SETTER_ANCHOR not found"

content = content.replace(FETCH_PROMISE_ANCHOR, NEW_FETCH_PROMISE, 1)
content = content.replace(FETCH_URL_ANCHOR, NEW_FETCH_URLS, 1)
content = content.replace(FETCH_SETTER_ANCHOR, NEW_FETCH_SETTERS, 1)
print("Added Phase XXXVI fetch logic.")

# 5. Handlers
HANDLER_ANCHOR = """  // Action: Stabilize Traversable Einstein-Rosen Wormhole Throat Metric
  const handleStabilizeWormholeThroat = async (gateId: string = "gate-sol-centauri-nexus-01", exoticMassKg: number = 1.5e15) => {
    setStabilizingWormholeThroat(true);
    try {
      const res = await fetch("/api/security/wormhole-transit/stabilize-throat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ gate_id: gateId, exotic_mass_kg: exoticMassKg }),
      });
      if (res.ok) {
        const data: WormholeStabilizationReceipt = await res.json();
        setWormholeReceipt(data);
      }
    } catch (err) {
      console.error("Wormhole throat stabilization failed", err);
    } finally {
      setStabilizingWormholeThroat(false);
    }
  };"""

NEW_HANDLERS = """  // Action: Stabilize Traversable Einstein-Rosen Wormhole Throat Metric
  const handleStabilizeWormholeThroat = async (gateId: string = "gate-sol-centauri-nexus-01", exoticMassKg: number = 1.5e15) => {
    setStabilizingWormholeThroat(true);
    try {
      const res = await fetch("/api/security/wormhole-transit/stabilize-throat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ gate_id: gateId, exotic_mass_kg: exoticMassKg }),
      });
      if (res.ok) {
        const data: WormholeStabilizationReceipt = await res.json();
        setWormholeReceipt(data);
      }
    } catch (err) {
      console.error("Wormhole throat stabilization failed", err);
    } finally {
      setStabilizingWormholeThroat(false);
    }
  };

  // Action: Dispatch Matrioshka Brain Exascale Quantum Computation
  const handleDispatchMatrioshkaCompute = async (shellId: string = "shell-tier-1-inner", flopsAllocatedYotta: number = 250.0) => {
    setDispatchingMatrioshkaCompute(true);
    try {
      const res = await fetch("/api/infrastructure/matrioshka-brain/dispatch-compute", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ shell_id: shellId, flops_allocated_yotta: flopsAllocatedYotta }),
      });
      if (res.ok) {
        const data: MatrioshkaDispatchReceipt = await res.json();
        setMatrioshkaReceipt(data);
      }
    } catch (err) {
      console.error("Matrioshka compute dispatch failed", err);
    } finally {
      setDispatchingMatrioshkaCompute(false);
    }
  };

  // Action: Distribute Milky Way Galactic Arm Photonic QKD Keys
  const handleDistributeGalacticKeys = async (constellationId: string = "const-sol-centauri-arc", keysBatchSize: number = 1000000) => {
    setDistributingGalacticKeys(true);
    try {
      const res = await fetch("/api/security/galactic-qkd/distribute-keys", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ constellation_id: constellationId, keys_batch_size: keysBatchSize }),
      });
      if (res.ok) {
        const data: GalacticKeyDistributionReceipt = await res.json();
        setGalacticQKDReceipt(data);
      }
    } catch (err) {
      console.error("Galactic QKD key distribution failed", err);
    } finally {
      setDistributingGalacticKeys(false);
    }
  };

  // Action: Retire Interstellar Entropy & Carbon Offsets under Basel VII Accord
  const handleRetireEntropyOffset = async (vaultId: string = "vault-orion-cloud-01", entropyPetajoules: number = 12000.0) => {
    setRetiringEntropyOffset(true);
    try {
      const res = await fetch("/api/finance/interstellar-entropy-dao/retire-offset", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, entropy_petajoules: entropyPetajoules }),
      });
      if (res.ok) {
        const data: EntropyRetirementReceipt = await res.json();
        setEntropyDAOReceipt(data);
      }
    } catch (err) {
      console.error("Entropy offset retirement failed", err);
    } finally {
      setRetiringEntropyOffset(false);
    }
  };"""

assert HANDLER_ANCHOR in content, "HANDLER_ANCHOR not found"
content = content.replace(HANDLER_ANCHOR, NEW_HANDLERS, 1)
print("Added Phase XXXVI handlers.")

# 6. Navigation Buttons
NAV_ANCHOR = """        <button
          type="button"
          data-testid="wormhole-transit-tab"
          onClick={() => setActiveTab("macro_wormhole_transit_perimeter")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "macro_wormhole_transit_perimeter"
              ? "border-purple-400 text-purple-300 bg-purple-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Compass className="w-4 h-4 text-purple-400" />
          Traversable Einstein-Rosen Wormhole Metric Corridor Gate
        </button>"""

NEW_NAV = """        <button
          type="button"
          data-testid="wormhole-transit-tab"
          onClick={() => setActiveTab("macro_wormhole_transit_perimeter")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "macro_wormhole_transit_perimeter"
              ? "border-purple-400 text-purple-300 bg-purple-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Compass className="w-4 h-4 text-purple-400" />
          Traversable Einstein-Rosen Wormhole Metric Corridor Gate
        </button>

        <button
          type="button"
          data-testid="matrioshka-brain-tab"
          onClick={() => setActiveTab("matrioshka_brain_computation_mesh")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "matrioshka_brain_computation_mesh"
              ? "border-blue-400 text-blue-300 bg-blue-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-blue-400" />
          Matrioshka Brain Nested Circumsolar Computational Swarm
        </button>

        <button
          type="button"
          data-testid="galactic-qkd-tab"
          onClick={() => setActiveTab("galactic_arm_qkd_repeater_constellation")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "galactic_arm_qkd_repeater_constellation"
              ? "border-teal-400 text-teal-300 bg-teal-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Network className="w-4 h-4 text-teal-400" />
          Milky Way Galactic Arm Photonic QKD Repeater Network
        </button>

        <button
          type="button"
          data-testid="interstellar-entropy-tab"
          onClick={() => setActiveTab("interstellar_carbon_credit_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "interstellar_carbon_credit_dao"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Waves className="w-4 h-4 text-emerald-400" />
          Kardashev Type-II Interstellar Carbon &amp; Entropy Offset DAO
        </button>"""

assert NAV_ANCHOR in content, "NAV_ANCHOR not found"
content = content.replace(NAV_ANCHOR, NEW_NAV, 1)
print("Added Phase XXXVI navigation buttons.")

# 7. JSX Panels
PANEL_ANCHOR = "    </div>\n  );\n}"
pos = content.rfind(PANEL_ANCHOR)
assert pos != -1, "PANEL_ANCHOR not found"

JSX_PANELS = """      {/* TAB 104: Matrioshka Brain Nested Circumsolar Computational Dyson Swarm */}
      {activeTab === "matrioshka_brain_computation_mesh" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-blue-950/40 via-slate-900/60 to-slate-950/80 border border-blue-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 text-[10px] font-mono font-bold tracking-wider uppercase rounded-full bg-blue-500/10 text-blue-400 border border-blue-500/20">
                  Directive 104 • Nested Dyson Computation
                </span>
                <span className="flex items-center gap-1 text-[11px] text-blue-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-blue-400 animate-pulse" />
                  {matrioshkaTelemetry?.status ?? "NESTED_DYSON_COMPUTATION_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Cpu className="w-5 h-5 text-blue-400" />
                Matrioshka Brain Nested Circumsolar Computational Dyson Swarm
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                4-tier nested thermodynamic reversible optical quantum computing mesh capturing stellar radiation gradients to deliver 1.4e42 FLOPS of Landauer-limit planetary simulation and stellar physics computation.
              </p>
            </div>

            <button
              type="button"
              data-testid="dispatch-matrioshka-compute-btn"
              onClick={() => handleDispatchMatrioshkaCompute()}
              disabled={dispatchingMatrioshkaCompute}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-blue-600 to-indigo-700 hover:from-blue-500 hover:to-indigo-600 text-white shadow-lg shadow-blue-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${dispatchingMatrioshkaCompute ? "animate-spin" : ""}`} />
              {dispatchingMatrioshkaCompute ? "Dispatching Exascale Quantum Pipeline..." : "Dispatch Matrioshka Compute"}
            </button>
          </div>

          {/* Receipt Banner */}
          {matrioshkaReceipt && (
            <div
              data-testid="matrioshka-dispatch-receipt"
              className="p-4 rounded-xl bg-blue-950/30 border border-blue-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-blue-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Matrioshka Compute Dispatch Receipt: {matrioshkaReceipt.dispatch_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Dyson Tier: <span className="font-mono text-blue-300 font-bold">{matrioshkaReceipt.shell_name}</span> | Budget: <span className="font-mono text-amber-300 font-bold">{matrioshkaReceipt.flops_allocated_yotta} YottaFLOPS</span> | Qubits: <span className="font-mono text-cyan-300 font-bold">{matrioshkaReceipt.optical_qubits_engaged.toLocaleString()} Cores</span> | Convergence: <span className="font-mono text-emerald-400 font-bold">{matrioshkaReceipt.simulation_convergence_fidelity_pct}%</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Thermodynamic dissipation constrained to {matrioshkaReceipt.thermal_dissipation_megawatts} MW; Landauer reversible computational efficiency verified at {matrioshkaReceipt.landauer_efficiency_pct}%.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-blue-500/20 text-blue-300 border border-blue-500/30 whitespace-nowrap">
                {matrioshkaReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Total Capacity</span>
              <p className="text-lg font-bold text-blue-400 mt-1 font-mono">
                {matrioshkaTelemetry?.total_computational_capacity_flops != null ? `${matrioshkaTelemetry.total_computational_capacity_flops.toExponential(1)} FLOPS` : "1.4e42 FLOPS"}
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Kardashev Exascale Optical Mesh</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Landauer Efficiency</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">
                {matrioshkaTelemetry?.landauer_energy_efficiency_pct ?? 99.94}%
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Reversible Quantum Limit</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Thermodynamic Delta</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">
                {matrioshkaTelemetry?.nested_thermodynamic_delta_kelvin ?? 270.0} K
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Nested Shell Temp Drop</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Optical Interconnect</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">
                {(matrioshkaTelemetry?.active_optical_interconnect_petabits ?? 8500.0).toLocaleString()} Pb/s
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Inter-Shell Laser Bus</span>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Cpu className="w-4 h-4 text-blue-400" />
              Nested Thermodynamic Dyson Compute Shells
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="pb-3 px-3">Shell ID</th>
                    <th className="pb-3 px-3">Dyson Shell Tier</th>
                    <th className="pb-3 px-3">Radius (AU)</th>
                    <th className="pb-3 px-3">Temp (K)</th>
                    <th className="pb-3 px-3">Capacity (FLOPS)</th>
                    <th className="pb-3 px-3">Cooling Delta</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {matrioshkaShells.map((s) => (
                    <tr key={s.shell_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{s.shell_id}</td>
                      <td className="py-3 px-3 text-blue-300 font-sans text-[11px] font-bold">{s.name}</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{s.radius_au} AU</td>
                      <td className="py-3 px-3 text-rose-400 font-bold">{s.operating_temp_kelvin} K</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{s.computational_capacity_flops.toExponential(1)}</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">-{s.cooling_gradient_kelvin} K</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-blue-500/10 text-blue-400 border border-blue-500/30">
                          {s.status}
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}

      {/* TAB 105: Milky Way Galactic Arm Photonic QKD Soliton Repeater Network */}
      {activeTab === "galactic_arm_qkd_repeater_constellation" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-teal-950/40 via-slate-900/60 to-slate-950/80 border border-teal-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 text-[10px] font-mono font-bold tracking-wider uppercase rounded-full bg-teal-500/10 text-teal-400 border border-teal-500/20">
                  Directive 105 • Galactic Quantum Key Network
                </span>
                <span className="flex items-center gap-1 text-[11px] text-teal-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-teal-400 animate-pulse" />
                  {galacticQKDPosture?.status ?? "ORION_CYGNUS_QKD_ENTANGLEMENT_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Network className="w-5 h-5 text-teal-400" />
                Milky Way Galactic Arm Photonic QKD Soliton Repeater Network
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Relativistic entanglement-swapping soliton laser repeaters spanning 10,000 lightyears across the Orion-Cygnus and Perseus arms distributing OTP cryptographic keys with 99.9995% Bell fidelity and zero eavesdropping leakage.
              </p>
            </div>

            <button
              type="button"
              data-testid="distribute-galactic-keys-btn"
              onClick={() => handleDistributeGalacticKeys()}
              disabled={distributingGalacticKeys}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-teal-600 to-cyan-700 hover:from-teal-500 hover:to-cyan-600 text-white shadow-lg shadow-teal-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${distributingGalacticKeys ? "animate-spin" : ""}`} />
              {distributingGalacticKeys ? "Distributing Bell-State OTP Keys..." : "Distribute Galactic Keys"}
            </button>
          </div>

          {/* Receipt Banner */}
          {galacticQKDReceipt && (
            <div
              data-testid="galactic-qkd-receipt"
              className="p-4 rounded-xl bg-teal-950/30 border border-teal-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-teal-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Galactic QKD Distribution Receipt: {galacticQKDReceipt.distribution_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Constellation: <span className="font-mono text-teal-300 font-bold">{galacticQKDReceipt.constellation_name}</span> | Sector: <span className="font-mono text-cyan-300 font-bold">{galacticQKDReceipt.target_sector}</span> | Keys Distributed: <span className="font-mono text-amber-300 font-bold">{galacticQKDReceipt.keys_distributed.toLocaleString()} OTP</span> | Bell Fidelity: <span className="font-mono text-emerald-400 font-bold">{galacticQKDReceipt.bell_fidelity_pct}%</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Eavesdropping detection confirmed negative (QBER: {galacticQKDReceipt.qber_pct}%); cipher standard: {galacticQKDReceipt.key_exchange_cipher}.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-teal-500/20 text-teal-300 border border-teal-500/30 whitespace-nowrap">
                {galacticQKDReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Arm Coverage Range</span>
              <p className="text-lg font-bold text-teal-400 mt-1 font-mono">
                {(galacticQKDPosture?.arm_coverage_range_lightyears ?? 10000.0).toLocaleString()} ly
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Orion-Cygnus Galactic Backbone</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Bell State Fidelity</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">
                {galacticQKDPosture?.bell_state_fidelity_pct ?? 99.9995}%
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Quantum Entanglement Purity</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">QKD Throughput Rate</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">
                {galacticQKDPosture?.quantum_key_distribution_rate_gbps ?? 480.0} Gbps
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Continuous Multi-Star Exchange</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Active Stellar Sectors</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">
                {galacticQKDPosture?.active_stellar_sectors ?? 64} Sectors
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Federated Planetary Enclaves</span>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Network className="w-4 h-4 text-teal-400" />
              Galactic Arm Entanglement-Swapping Soliton Constellations
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="pb-3 px-3">Constellation ID</th>
                    <th className="pb-3 px-3">Relay Constellation Name</th>
                    <th className="pb-3 px-3">Galactic Sector</th>
                    <th className="pb-3 px-3">Span (ly)</th>
                    <th className="pb-3 px-3">Repeater Nodes</th>
                    <th className="pb-3 px-3">QBER</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {galacticQKDConstellations.map((c) => (
                    <tr key={c.constellation_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{c.constellation_id}</td>
                      <td className="py-3 px-3 text-teal-300 font-sans text-[11px] font-bold">{c.name}</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[11px] font-bold">{c.sector}</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{c.span_lightyears.toLocaleString()} ly</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{c.repeater_nodes}</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">{c.qber_pct}%</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-teal-500/10 text-teal-400 border border-teal-500/30">
                          {c.status}
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}

      {/* TAB 106: Kardashev Type-II Interstellar Carbon & Entropy Offset DAO */}
      {activeTab === "interstellar_carbon_credit_dao" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-emerald-950/40 via-slate-900/60 to-slate-950/80 border border-emerald-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 text-[10px] font-mono font-bold tracking-wider uppercase rounded-full bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
                  Directive 106 • Basel VII Entropy DAO
                </span>
                <span className="flex items-center gap-1 text-[11px] text-emerald-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse" />
                  {entropyDAOSummary?.status ?? "BASEL_VII_ENTROPY_OFFSET_TRADING_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Waves className="w-5 h-5 text-emerald-400" />
                Kardashev Type-II Interstellar Carbon &amp; Entropy Offset DAO (S-DAO)
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Sovereign autonomous DAO clearing petajoule thermodynamic entropy debits and molecular carbon credits under the Basel VII Accord, neutralizing Dyson radiation thermal waste against molecular cloud sinks.
              </p>
            </div>

            <button
              type="button"
              data-testid="retire-entropy-offset-btn"
              onClick={() => handleRetireEntropyOffset()}
              disabled={retiringEntropyOffset}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-emerald-600 to-green-700 hover:from-emerald-500 hover:to-green-600 text-white shadow-lg shadow-emerald-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${retiringEntropyOffset ? "animate-spin" : ""}`} />
              {retiringEntropyOffset ? "Retiring Entropy & Carbon Credits..." : "Retire Entropy Offset"}
            </button>
          </div>

          {/* Receipt Banner */}
          {entropyDAOReceipt && (
            <div
              data-testid="entropy-retire-receipt"
              className="p-4 rounded-xl bg-emerald-950/30 border border-emerald-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-emerald-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Entropy Offset Retirement Receipt: {entropyDAOReceipt.retirement_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Sink Vault: <span className="font-mono text-emerald-300 font-bold">{entropyDAOReceipt.vault_name}</span> | Offset: <span className="font-mono text-cyan-300 font-bold">{entropyDAOReceipt.entropy_retired_petajoules.toLocaleString()} PJ</span> | Settlement: <span className="font-mono text-amber-300 font-bold">${(entropyDAOReceipt.settlement_usd / 1e6).toFixed(2)}M USD</span> | Certificate: <span className="font-mono text-emerald-400 font-bold">{entropyDAOReceipt.offset_certificate_id}</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Molecular cloud carbon equivalent sequestration verified at {entropyDAOReceipt.carbon_equivalent_sequestration_megatons.toLocaleString()} Mt under Basel VII Accord protocol.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 whitespace-nowrap">
                {entropyDAOReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Underwritten Offset Collateral</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">
                ${((entropyDAOSummary?.underwritten_offset_collateral_usd ?? 320000000000.0) / 1e9).toFixed(2)}B USD
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Basel VII Sovereign Reserve</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Neutralized Waste</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">
                {(entropyDAOSummary?.neutralized_thermal_waste_petawatts ?? 12500.0).toLocaleString()} PW
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Circumsolar Thermal Sink</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Carbon Sequestration</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">
                {entropyDAOSummary?.molecular_cloud_carbon_sequestration_gt ?? 450.0} Gt
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Molecular Cloud Binding</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Participating DAOs</span>
              <p className="text-lg font-bold text-violet-400 mt-1 font-mono">
                {entropyDAOSummary?.active_participating_sovereign_daos ?? 42} DAOs
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Multi-Stellar Autonomous Mesh</span>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Waves className="w-4 h-4 text-emerald-400" />
              Deep-Space Molecular Cloud Thermodynamic Sink Vaults
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="pb-3 px-3">Vault ID</th>
                    <th className="pb-3 px-3">Sink Vault Name</th>
                    <th className="pb-3 px-3">Astronomical Locus</th>
                    <th className="pb-3 px-3">Capacity (PJ)</th>
                    <th className="pb-3 px-3">Price / PJ (USD)</th>
                    <th className="pb-3 px-3">Cooling Efficiency</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {entropyDAOVaults.map((v) => (
                    <tr key={v.vault_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{v.vault_id}</td>
                      <td className="py-3 px-3 text-emerald-300 font-sans text-[11px] font-bold">{v.name}</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[11px] font-bold">{v.location}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{(v.capacity_petajoules / 1e6).toFixed(1)}M PJ</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">${v.price_per_petajoule_usd.toLocaleString()}</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">{v.cooling_efficiency_pct}%</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                          {v.status}
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}
"""

content = content[:pos] + JSX_PANELS + content[pos:]
print("Added Phase XXXVI JSX panels.")

with open(STUDIO_PATH, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated GlobalScaleSyndicateStudio.tsx for Phase XXXVI successfully!")
