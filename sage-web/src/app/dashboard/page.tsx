"use client";

import { useState, useEffect } from "react";
import dynamic from "next/dynamic";
import {
  LayoutDashboard,
  TrendingUp,
  Clock,
  Activity,
  GitBranch,
  Shield,
  Sparkles,
  Radar,
  ShieldAlert,
  FileCheck,
  FileText,
  HeartPulse,
  Rss,
  Globe,
  Swords,
  Radio,
  AlertTriangle,
  Flame,
  Biohazard,
  ScrollText,
  Network,
  Crosshair,
  ShieldCheck,
  Lock,
  Cpu,
  Terminal,
  Server,
  Cloud,
  Package,
  Search,
  AlertOctagon,
  Database,
  Share2,
  GitPullRequest,
  Fingerprint,
  PackageCheck,
  Bot,
  KeyRound,
  Microscope,
  Coins,
  Zap,
  Skull,
  FileCheck2,
  Grid3X3,
  Code2,
  Globe2,
  HardDrive,
  Compass,
  Scale,
  Antenna,
  Dna,
  Waves,
  Brain,
  Atom,
  Scissors,
  Rocket,
  Satellite,
  Sun,
  Plane,
  Orbit,
  Binary,
  Mountain,
  Layers,
  Wind,
  RotateCcw,
  Filter,
  TrendingDown,
  Award,
  Box,
  Maximize2,
  FlipHorizontal,
  BatteryCharging,
  GitCommitHorizontal,
  GitMerge,
  GitFork,
  Infinity as InfinityIcon,
  Hexagon,
  X,
} from "lucide-react";
const DashboardOverview = dynamic(() => import("@/components/DashboardOverview").then((m) => m.DashboardOverview), { ssr: false });
const ScheduleManager = dynamic(() => import("@/components/ScheduleManager").then((m) => m.ScheduleManager), { ssr: false });
const ASMTimeline = dynamic(() => import("@/components/ASMTimeline").then((m) => m.ASMTimeline), { ssr: false });
const AutoFixPanel = dynamic(() => import("@/components/AutoFixPanel").then((m) => m.AutoFixPanel), { ssr: false });
const AICopilot = dynamic(() => import("@/components/AICopilot").then((m) => m.AICopilot), { ssr: false });
const IntelligenceHub = dynamic(() => import("@/components/IntelligenceHub").then((m) => m.IntelligenceHub), { ssr: false });
const RedTeamPanel = dynamic(() => import("@/components/RedTeamPanel").then((m) => m.RedTeamPanel), { ssr: false });
const ComplianceCenter = dynamic(() => import("@/components/ComplianceCenter").then((m) => m.ComplianceCenter), { ssr: false });
const SystemHealth = dynamic(() => import("@/components/SystemHealth").then((m) => m.SystemHealth), { ssr: false });
const ThreatFeed = dynamic(() => import("@/components/ThreatFeed").then((m) => m.ThreatFeed), { ssr: false });
const SecurityPosture = dynamic(() => import("@/components/SecurityPosture").then((m) => m.SecurityPosture), { ssr: false });
const WarRoom = dynamic(() => import("@/components/WarRoom").then((m) => m.WarRoom), { ssr: false });
const ObservabilityDashboard = dynamic(() => import("@/components/ObservabilityDashboard").then((m) => m.ObservabilityDashboard), { ssr: false });
const HoneypotCenter = dynamic(() => import("@/components/HoneypotCenter").then((m) => m.HoneypotCenter), { ssr: false });
const AIConsensusArena = dynamic(() => import("@/components/AIConsensusArena").then((m) => m.AIConsensusArena), { ssr: false });
const DeepAnalysisPanel = dynamic(() => import("@/components/DeepAnalysisPanel").then((m) => m.DeepAnalysisPanel), { ssr: false });
const DetonationChamber = dynamic(() => import("@/components/DetonationChamber").then((m) => m.DetonationChamber), { ssr: false });
const ThreatRuleSynthesizer = dynamic(() => import("@/components/ThreatRuleSynthesizer").then((m) => m.ThreatRuleSynthesizer), { ssr: false });
const IncidentCenter = dynamic(() => import("@/components/IncidentCenter").then((m) => m.IncidentCenter), { ssr: false });
const DefenseGridMonitor = dynamic(() => import("@/components/DefenseGridMonitor").then((m) => m.DefenseGridMonitor), { ssr: false });
const CyberRangeArena = dynamic(() => import("@/components/CyberRangeArena").then((m) => m.CyberRangeArena), { ssr: false });
const EnterpriseSecurityHub = dynamic(() => import("@/components/EnterpriseSecurityHub").then((m) => m.EnterpriseSecurityHub), { ssr: false });
const ZeroEgressEnclave = dynamic(() => import("@/components/ZeroEgressEnclave").then((m) => m.ZeroEgressEnclave), { ssr: false });
const ThreatModelingStudio = dynamic(() => import("@/components/ThreatModelingStudio").then((m) => m.ThreatModelingStudio), { ssr: false });
const QuantumSafeStudio = dynamic(() => import("@/components/QuantumSafeStudio").then((m) => m.QuantumSafeStudio), { ssr: false });
const EBPFTelemetryMonitor = dynamic(() => import("@/components/EBPFTelemetryMonitor").then((m) => m.EBPFTelemetryMonitor), { ssr: false });
const CSPMHub = dynamic(() => import("@/components/CSPMHub").then((m) => m.CSPMHub), { ssr: false });
const SupplyChainStudio = dynamic(() => import("@/components/SupplyChainStudio").then((m) => m.SupplyChainStudio), { ssr: false });
const ZTNAManager = dynamic(() => import("@/components/ZTNAManager").then((m) => m.ZTNAManager), { ssr: false });
const AdversaryMatrixViewer = dynamic(() => import("@/components/AdversaryMatrixViewer").then((m) => m.AdversaryMatrixViewer), { ssr: false });
const EASMHunter = dynamic(() => import("@/components/EASMHunter").then((m) => m.EASMHunter), { ssr: false });
const AISOCCommandCenter = dynamic(() => import("@/components/AISOCCommandCenter").then((m) => m.AISOCCommandCenter), { ssr: false });
const ThreatHuntingStudio = dynamic(() => import("@/components/ThreatHuntingStudio").then((m) => m.ThreatHuntingStudio), { ssr: false });
const AntiRansomwareShield = dynamic(() => import("@/components/AntiRansomwareShield").then((m) => m.AntiRansomwareShield), { ssr: false });
const DSPMHub = dynamic(() => import("@/components/DSPMHub").then((m) => m.DSPMHub), { ssr: false });
const CTIHub = dynamic(() => import("@/components/CTIHub").then((m) => m.CTIHub), { ssr: false });
const AdversaryEmulationStudio = dynamic(() => import("@/components/AdversaryEmulationStudio").then((m) => m.AdversaryEmulationStudio), { ssr: false });
const IaCDriftEngine = dynamic(() => import("@/components/IaCDriftEngine").then((m) => m.IaCDriftEngine), { ssr: false });
const SBOMVexStudio = dynamic(() => import("@/components/SBOMVexStudio").then((m) => m.SBOMVexStudio), { ssr: false });
const ITDRCommandCenter = dynamic(() => import("@/components/ITDRCommandCenter").then((m) => m.ITDRCommandCenter), { ssr: false });
const CARTHub = dynamic(() => import("@/components/CARTHub").then((m) => m.CARTHub), { ssr: false });
const AISPMCommandCenter = dynamic(() => import("@/components/AISPMCommandCenter").then((m) => m.AISPMCommandCenter), { ssr: false });
const KMSHSMStudio = dynamic(() => import("@/components/KMSHSMStudio").then((m) => m.KMSHSMStudio), { ssr: false });
const BloodHoundStudio = dynamic(() => import("@/components/BloodHoundStudio").then((m) => m.BloodHoundStudio), { ssr: false });
const ForensicsLab = dynamic(() => import("@/components/ForensicsLab").then((m) => m.ForensicsLab), { ssr: false });
const APIShieldCenter = dynamic(() => import("@/components/APIShieldCenter").then((m) => m.APIShieldCenter), { ssr: false });
const Web3SecurityStudio = dynamic(() => import("@/components/Web3SecurityStudio").then((m) => m.Web3SecurityStudio), { ssr: false });
const SDNShieldStudio = dynamic(() => import("@/components/SDNShieldStudio").then((m) => m.SDNShieldStudio), { ssr: false });
const DarkWebRadarCenter = dynamic(() => import("@/components/DarkWebRadarCenter").then((m) => m.DarkWebRadarCenter), { ssr: false });
const ZKPComplianceStudio = dynamic(() => import("@/components/ZKPComplianceStudio").then((m) => m.ZKPComplianceStudio), { ssr: false });
const D3FENDMatrixViewer = dynamic(() => import("@/components/D3FENDMatrixViewer").then((m) => m.D3FENDMatrixViewer), { ssr: false });
const HardwareEnclaveStudio = dynamic(() => import("@/components/HardwareEnclaveStudio").then((m) => m.HardwareEnclaveStudio), { ssr: false });
const ThreatHuntingSwarmStudio = dynamic(() => import("@/components/ThreatHuntingSwarmStudio").then((m) => m.ThreatHuntingSwarmStudio), { ssr: false });
const CanaryFabricCenter = dynamic(() => import("@/components/CanaryFabricCenter").then((m) => m.CanaryFabricCenter), { ssr: false });
const SymbolicDeobfuscatorStudio = dynamic(() => import("@/components/SymbolicDeobfuscatorStudio").then((m) => m.SymbolicDeobfuscatorStudio), { ssr: false });
const WorkloadIdentityStudio = dynamic(() => import("@/components/WorkloadIdentityStudio").then((m) => m.WorkloadIdentityStudio), { ssr: false });
const MicroHotpatchStudio = dynamic(() => import("@/components/MicroHotpatchStudio").then((m) => m.MicroHotpatchStudio), { ssr: false });
const CASRedTeamStudio = dynamic(() => import("@/components/CASRedTeamStudio").then((m) => m.CASRedTeamStudio), { ssr: false });
const APTAttributionCenter = dynamic(() => import("@/components/APTAttributionCenter").then((m) => m.APTAttributionCenter), { ssr: false });
const CloudForensicsVault = dynamic(() => import("@/components/CloudForensicsVault").then((m) => m.CloudForensicsVault), { ssr: false });
const CrossPlaneMeshStudio = dynamic(() => import("@/components/CrossPlaneMeshStudio").then((m) => m.CrossPlaneMeshStudio), { ssr: false });
const KyberMeshVPNStudio = dynamic(() => import("@/components/KyberMeshVPNStudio").then((m) => m.KyberMeshVPNStudio), { ssr: false });
const LabyrinthHoneynetStudio = dynamic(() => import("@/components/LabyrinthHoneynetStudio").then((m) => m.LabyrinthHoneynetStudio), { ssr: false });
const AirGapLLMGuardStudio = dynamic(() => import("@/components/AirGapLLMGuardStudio").then((m) => m.AirGapLLMGuardStudio), { ssr: false });
const FirmwareAttestationStudio = dynamic(() => import("@/components/FirmwareAttestationStudio").then((m) => m.FirmwareAttestationStudio), { ssr: false });
const IndustrialSCADAShieldStudio = dynamic(() => import("@/components/IndustrialSCADAShieldStudio").then((m) => m.IndustrialSCADAShieldStudio), { ssr: false });
const RegulatoryIncidentCommanderStudio = dynamic(() => import("@/components/RegulatoryIncidentCommanderStudio").then((m) => m.RegulatoryIncidentCommanderStudio), { ssr: false });
const Telecom5GSliceStudio = dynamic(() => import("@/components/Telecom5GSliceStudio").then((m) => m.Telecom5GSliceStudio), { ssr: false });
const OrbitalLaserMeshStudio = dynamic(() => import("@/components/OrbitalLaserMeshStudio").then((m) => m.OrbitalLaserMeshStudio), { ssr: false });
const AIImmuneDefenseStudio = dynamic(() => import("@/components/AIImmuneDefenseStudio").then((m) => m.AIImmuneDefenseStudio), { ssr: false });
const SubseaCableStudio = dynamic(() => import("@/components/SubseaCableStudio").then((m) => m.SubseaCableStudio), { ssr: false });
const NeuralBCIStudio = dynamic(() => import("@/components/NeuralBCIStudio").then((m) => m.NeuralBCIStudio), { ssr: false });
const InterGridFailoverStudio = dynamic(() => import("@/components/InterGridFailoverStudio").then((m) => m.InterGridFailoverStudio), { ssr: false });
const AIModelDePoisonStudio = dynamic(() => import("@/components/AIModelDePoisonStudio").then((m) => m.AIModelDePoisonStudio), { ssr: false });
const SpaceGroundQKDStudio = dynamic(() => import("@/components/SpaceGroundQKDStudio").then((m) => m.SpaceGroundQKDStudio), { ssr: false });
const KineticDroneShieldStudio = dynamic(() => import("@/components/KineticDroneShieldStudio").then((m) => m.KineticDroneShieldStudio), { ssr: false });
const NeuromorphicSNNStudio = dynamic(() => import("@/components/NeuromorphicSNNStudio").then((m) => m.NeuromorphicSNNStudio), { ssr: false });
const DeepSpaceLaserStudio = dynamic(() => import("@/components/DeepSpaceLaserStudio").then((m) => m.DeepSpaceLaserStudio), { ssr: false });
const HypersonicDefenseStudio = dynamic(() => import("@/components/HypersonicDefenseStudio").then((m) => m.HypersonicDefenseStudio), { ssr: false });
const PhotonicQuantumStudio = dynamic(() => import("@/components/PhotonicQuantumStudio").then((m) => m.PhotonicQuantumStudio), { ssr: false });
const GeomagneticShieldStudio = dynamic(() => import("@/components/GeomagneticShieldStudio").then((m) => m.GeomagneticShieldStudio), { ssr: false });
const HAPSStratosphereStudio = dynamic(() => import("@/components/HAPSStratosphereStudio").then((m) => m.HAPSStratosphereStudio), { ssr: false });
const MarineSonarStudio = dynamic(() => import("@/components/MarineSonarStudio").then((m) => m.MarineSonarStudio), { ssr: false });
const OrbitalDebrisStudio = dynamic(() => import("@/components/OrbitalDebrisStudio").then((m) => m.OrbitalDebrisStudio), { ssr: false });
const AirgapExploitStudio = dynamic(() => import("@/components/AirgapExploitStudio").then((m) => m.AirgapExploitStudio), { ssr: false });
const NeutrinoArrayStudio = dynamic(() => import("@/components/NeutrinoArrayStudio").then((m) => m.NeutrinoArrayStudio), { ssr: false });
const CognitiveEWStudio = dynamic(() => import("@/components/CognitiveEWStudio").then((m) => m.CognitiveEWStudio), { ssr: false });
const AtomicClockStudio = dynamic(() => import("@/components/AtomicClockStudio").then((m) => m.AtomicClockStudio), { ssr: false });
const GravitationalSeismicStudio = dynamic(() => import("@/components/GravitationalSeismicStudio").then((m) => m.GravitationalSeismicStudio), { ssr: false });
const CounterQuantumStudio = dynamic(() => import("@/components/CounterQuantumStudio").then((m) => m.CounterQuantumStudio), { ssr: false });
const PlasmaShieldStudio = dynamic(() => import("@/components/PlasmaShieldStudio").then((m) => m.PlasmaShieldStudio), { ssr: false });
const CisLunarRelayStudio = dynamic(() => import("@/components/CisLunarRelayStudio").then((m) => m.CisLunarRelayStudio), { ssr: false });
const MuonTomographyStudio = dynamic(() => import("@/components/MuonTomographyStudio").then((m) => m.MuonTomographyStudio), { ssr: false });
const AntimatterContainmentStudio = dynamic(() => import("@/components/AntimatterContainmentStudio").then((m) => m.AntimatterContainmentStudio), { ssr: false });
const RedTeamClusterStudio = dynamic(() => import("@/components/RedTeamClusterStudio").then((m) => m.RedTeamClusterStudio), { ssr: false });
const SolarSailLaserStudio = dynamic(() => import("@/components/SolarSailLaserStudio").then((m) => m.SolarSailLaserStudio), { ssr: false });
const MagnetosphereDynamoStudio = dynamic(() => import("@/components/MagnetosphereDynamoStudio").then((m) => m.MagnetosphereDynamoStudio), { ssr: false });
const MantleGeoneutrinoStudio = dynamic(() => import("@/components/MantleGeoneutrinoStudio").then((m) => m.MantleGeoneutrinoStudio), { ssr: false });
const QuantumGravitationalStudio = dynamic(() => import("@/components/QuantumGravitationalStudio").then((m) => m.QuantumGravitationalStudio), { ssr: false });
const TachyonHorizonStudio = dynamic(() => import("@/components/TachyonHorizonStudio").then((m) => m.TachyonHorizonStudio), { ssr: false });
const SingularityContainmentStudio = dynamic(() => import("@/components/SingularityContainmentStudio").then((m) => m.SingularityContainmentStudio), { ssr: false });
const ClusterFederationStudio = dynamic(() => import("@/components/ClusterFederationStudio").then((m) => m.ClusterFederationStudio), { ssr: false });
const DarkEnergyStudio = dynamic(() => import("@/components/DarkEnergyStudio").then((m) => m.DarkEnergyStudio), { ssr: false });
const CasimirVacuumStudio = dynamic(() => import("@/components/CasimirVacuumStudio").then((m) => m.CasimirVacuumStudio), { ssr: false });
const AnyonBraidingStudio = dynamic(() => import("@/components/AnyonBraidingStudio").then((m) => m.AnyonBraidingStudio), { ssr: false });
const QKDSpaceMeshStudio = dynamic(() => import("@/components/QKDSpaceMeshStudio").then((m) => m.QKDSpaceMeshStudio), { ssr: false });
const DeSitterRepulsionStudio = dynamic(() => import("@/components/DeSitterRepulsionStudio").then((m) => m.DeSitterRepulsionStudio), { ssr: false });
const CalabiYauModuliStudio = dynamic(() => import("@/components/CalabiYauModuliStudio").then((m) => m.CalabiYauModuliStudio), { ssr: false });
const CauchyChronologyStudio = dynamic(() => import("@/components/CauchyChronologyStudio").then((m) => m.CauchyChronologyStudio), { ssr: false });
const HyperspectralInterceptorStudio = dynamic(() => import("@/components/HyperspectralInterceptorStudio").then((m) => m.HyperspectralInterceptorStudio), { ssr: false });
const EverettBranchStudio = dynamic(() => import("@/components/EverettBranchStudio").then((m) => m.EverettBranchStudio), { ssr: false });
const ERBridgeSiphonStudio = dynamic(() => import("@/components/ERBridgeSiphonStudio").then((m) => m.ERBridgeSiphonStudio), { ssr: false });
const FalseVacuumShieldStudio = dynamic(() => import("@/components/FalseVacuumShieldStudio").then((m) => m.FalseVacuumShieldStudio), { ssr: false });
const OrbitalHPMStudio = dynamic(() => import("@/components/OrbitalHPMStudio").then((m) => m.OrbitalHPMStudio), { ssr: false });
const InflatonReheatingStudio = dynamic(() => import("@/components/InflatonReheatingStudio").then((m) => m.InflatonReheatingStudio), { ssr: false });
const RandallSundrumStudio = dynamic(() => import("@/components/RandallSundrumStudio").then((m) => m.RandallSundrumStudio), { ssr: false });
const CosmicCensorshipStudio = dynamic(() => import("@/components/CosmicCensorshipStudio").then((m) => m.CosmicCensorshipStudio), { ssr: false });
const DeepCrustalMHDStudio = dynamic(() => import("@/components/DeepCrustalMHDStudio").then((m) => m.DeepCrustalMHDStudio), { ssr: false });
const RyuTakayanagiStudio = dynamic(() => import("@/components/RyuTakayanagiStudio").then((m) => m.RyuTakayanagiStudio), { ssr: false });
const DBraneTadpoleStudio = dynamic(() => import("@/components/DBraneTadpoleStudio").then((m) => m.DBraneTadpoleStudio), { ssr: false });
const NovikovGeodesicStudio = dynamic(() => import("@/components/NovikovGeodesicStudio").then((m) => m.NovikovGeodesicStudio), { ssr: false });
const MHDPlasmaStealthStudio = dynamic(() => import("@/components/MHDPlasmaStealthStudio").then((m) => m.MHDPlasmaStealthStudio), { ssr: false });
const AsymptoticSafetyStudio = dynamic(() => import("@/components/AsymptoticSafetyStudio").then((m) => m.AsymptoticSafetyStudio), { ssr: false });
const HoravaLifshitzStudio = dynamic(() => import("@/components/HoravaLifshitzStudio").then((m) => m.HoravaLifshitzStudio), { ssr: false });
const CentesimalQuantumGravityStudio = dynamic(() => import("@/components/CentesimalQuantumGravityStudio").then((m) => m.CentesimalQuantumGravityStudio), { ssr: false });
const MagnetoInertialFusionStudio = dynamic(() => import("@/components/MagnetoInertialFusionStudio").then((m) => m.MagnetoInertialFusionStudio), { ssr: false });
const TeleparallelGravityStudio = dynamic(() => import("@/components/TeleparallelGravityStudio"), { ssr: false });
const SpinFoamStudio = dynamic(() => import("@/components/SpinFoamStudio"), { ssr: false });
const NonCommutativeSpacetimeStudio = dynamic(() => import("@/components/NonCommutativeSpacetimeStudio"), { ssr: false });
const AntimatterFusionStudio = dynamic(() => import("@/components/AntimatterFusionStudio"), { ssr: false });
const StringFieldTheoryStudio = dynamic(() => import("@/components/StringFieldTheoryStudio"), { ssr: false });
const MirrorSymmetryStudio = dynamic(() => import("@/components/MirrorSymmetryStudio"), { ssr: false });
const FibonacciAnyonStudio = dynamic(() => import("@/components/FibonacciAnyonStudio"), { ssr: false });
const MonopoleBatteryStudio = dynamic(() => import("@/components/MonopoleBatteryStudio"), { ssr: false });
const MTheoryG2Studio = dynamic(() => import("@/components/MTheoryG2Studio"), { ssr: false });
const HaPPYHolographicStudio = dynamic(() => import("@/components/HaPPYHolographicStudio"), { ssr: false });
const KTheoryDBraneStudio = dynamic(() => import("@/components/KTheoryDBraneStudio"), { ssr: false });
const KugelblitzHawkingStudio = dynamic(() => import("@/components/KugelblitzHawkingStudio"), { ssr: false });
const AmplituhedronScatteringStudio = dynamic(() => import("@/components/AmplituhedronScatteringStudio"), { ssr: false });
const TwistorHolonomyStudio = dynamic(() => import("@/components/TwistorHolonomyStudio"), { ssr: false });
const CausalSetLatticeStudio = dynamic(() => import("@/components/CausalSetLatticeStudio"), { ssr: false });
const SchwingerVacuumStudio = dynamic(() => import("@/components/SchwingerVacuumStudio"), { ssr: false });
const ChernSimonsTQFTStudio = dynamic(() => import("@/components/ChernSimonsTQFTStudio"), { ssr: false });
const QuantumExtremalIslandStudio = dynamic(() => import("@/components/QuantumExtremalIslandStudio"), { ssr: false });
const GeometricLanglandsStudio = dynamic(() => import("@/components/GeometricLanglandsStudio"), { ssr: false });
const AlcubierreLentzWarpStudio = dynamic(() => import("@/components/AlcubierreLentzWarpStudio"), { ssr: false });
const CelestialHolographyStudio = dynamic(() => import("@/components/CelestialHolographyStudio"), { ssr: false });
const NonInvertibleSymTFTStudio = dynamic(() => import("@/components/NonInvertibleSymTFTStudio"), { ssr: false });
const ConformalBootstrapStudio = dynamic(() => import("@/components/ConformalBootstrapStudio"), { ssr: false });
const AxionHaloscopeStudio = dynamic(() => import("@/components/AxionHaloscopeStudio"), { ssr: false });
const SwamplandWGCStudio = dynamic(() => import("@/components/SwamplandWGCStudio"), { ssr: false });
const SYKChaosStudio = dynamic(() => import("@/components/SYKChaosStudio"), { ssr: false });
const TMFCohomologyStudio = dynamic(() => import("@/components/TMFCohomologyStudio"), { ssr: false });
const ErgosphereSpinStudio = dynamic(() => import("@/components/ErgosphereSpinStudio"), { ssr: false });
const ComplexityHolographyStudio = dynamic(() => import("@/components/ComplexityHolographyStudio"), { ssr: false });
const CarrollianHolographyStudio = dynamic(() => import("@/components/CarrollianHolographyStudio"), { ssr: false });
const ModularBootstrapStudio = dynamic(() => import("@/components/ModularBootstrapStudio"), { ssr: false });
const CasimirSagnacStudio = dynamic(() => import("@/components/CasimirSagnacStudio"), { ssr: false });
const JTWormholeStudio = dynamic(() => import("@/components/JTWormholeStudio"), { ssr: false });
const DSStaticPatchStudio = dynamic(() => import("@/components/DSStaticPatchStudio"), { ssr: false });
const HigherFormTwoGroupStudio = dynamic(() => import("@/components/HigherFormTwoGroupStudio"), { ssr: false });
const UnruhRindlerStudio = dynamic(() => import("@/components/UnruhRindlerStudio"), { ssr: false });
const MatrixBFSSFuzzballStudio = dynamic(() => import("@/components/MatrixBFSSFuzzballStudio"), { ssr: false });
const CFTDefectBCFTStudio = dynamic(() => import("@/components/CFTDefectBCFTStudio"), { ssr: false });
const EntanglementWedgeStudio = dynamic(() => import("@/components/EntanglementWedgeStudio"), { ssr: false });
const BlochSchwingerStudio = dynamic(() => import("@/components/BlochSchwingerStudio"), { ssr: false });
const MERATensorRenormStudio = dynamic(() => import("@/components/MERATensorRenormStudio"), { ssr: false });
const AlgebraicQFTHaagStudio = dynamic(() => import("@/components/AlgebraicQFTHaagStudio"), { ssr: false });
const SkyrmionInstantonStudio = dynamic(() => import("@/components/SkyrmionInstantonStudio"), { ssr: false });
const TimeCrystalPowerStudio = dynamic(() => import("@/components/TimeCrystalPowerStudio"), { ssr: false });
const SubfactorJonesPlanarStudio = dynamic(() => import("@/components/SubfactorJonesPlanarStudio"), { ssr: false });
const BVBRSTCohomologyStudio = dynamic(() => import("@/components/BVBRSTCohomologyStudio"), { ssr: false });
const PAdicHolographyStudio = dynamic(() => import("@/components/PAdicHolographyStudio"), { ssr: false });
const SpinCaloritronicPowerStudio = dynamic(() => import("@/components/SpinCaloritronicPowerStudio"), { ssr: false });
const ToposGrothendieckStudio = dynamic(() => import("@/components/ToposGrothendieckStudio"), { ssr: false });
const MotivicGaloisStudio = dynamic(() => import("@/components/MotivicGaloisStudio"), { ssr: false });
const ResurgenceTransseriesStudio = dynamic(() => import("@/components/ResurgenceTransseriesStudio"), { ssr: false });
const BerryCurvaturePowerStudio = dynamic(() => import("@/components/BerryCurvaturePowerStudio"), { ssr: false });
const FactorizationHomologyStudio = dynamic(() => import("@/components/FactorizationHomologyStudio"), { ssr: false });
const CondensedLiquidMathStudio = dynamic(() => import("@/components/CondensedLiquidMathStudio"), { ssr: false });
const DerivedShiftedSymplecticStudio = dynamic(() => import("@/components/DerivedShiftedSymplecticStudio"), { ssr: false });
const QuantumThermoelectricPowerStudio = dynamic(() => import("@/components/QuantumThermoelectricPowerStudio"), { ssr: false });
const HitchinModuliStudio = dynamic(() => import("@/components/HitchinModuliStudio"), { ssr: false });
const GeometricSatakeStudio = dynamic(() => import("@/components/GeometricSatakeStudio"), { ssr: false });
const HomotopyUnivalenceStudio = dynamic(() => import("@/components/HomotopyUnivalenceStudio"), { ssr: false });
const TwistedSupergridPowerStudio = dynamic(() => import("@/components/TwistedSupergridPowerStudio"), { ssr: false });
const ChromaticMoravaStudio = dynamic(() => import("@/components/ChromaticMoravaStudio"), { ssr: false });
const FukayaFloerStudio = dynamic(() => import("@/components/FukayaFloerStudio"), { ssr: false });
const OperadicBarCobarStudio = dynamic(() => import("@/components/OperadicBarCobarStudio"), { ssr: false });
const KagomeSupergridPowerStudio = dynamic(() => import("@/components/KagomeSupergridPowerStudio"), { ssr: false });
const ClusterAssociahedronStudio = dynamic(() => import("@/components/ClusterAssociahedronStudio"), { ssr: false });
const QuantumYangianStudio = dynamic(() => import("@/components/QuantumYangianStudio"), { ssr: false });
const InfinityCobordismStudio = dynamic(() => import("@/components/InfinityCobordismStudio"), { ssr: false });
const AltermagneticSupergridPowerStudio = dynamic(() => import("@/components/AltermagneticSupergridPowerStudio"), { ssr: false });
const KhovanovFoamStudio = dynamic(() => import("@/components/KhovanovFoamStudio"), { ssr: false });
const SpectralSchemeStudio = dynamic(() => import("@/components/SpectralSchemeStudio"), { ssr: false });
const QuantumCohomologyStudio = dynamic(() => import("@/components/QuantumCohomologyStudio"), { ssr: false });
const WeylSupergridPowerStudio = dynamic(() => import("@/components/WeylSupergridPowerStudio"), { ssr: false });
const DonaldsonThomasStudio = dynamic(() => import("@/components/DonaldsonThomasStudio"), { ssr: false });
const FloerNovikovStudio = dynamic(() => import("@/components/FloerNovikovStudio"), { ssr: false });
const BeilinsonDrinfeldStudio = dynamic(() => import("@/components/BeilinsonDrinfeldStudio"), { ssr: false });
const MajoranaSupergridPowerStudio = dynamic(() => import("@/components/MajoranaSupergridPowerStudio"), { ssr: false });
const SeibergWittenStudio = dynamic(() => import("@/components/SeibergWittenStudio"), { ssr: false });
const HeegaardFloerStudio = dynamic(() => import("@/components/HeegaardFloerStudio"), { ssr: false });
const GeometricSatakeAffineStudio = dynamic(() => import("@/components/GeometricSatakeAffineStudio"), { ssr: false });
const DiamagneticSupergridPowerStudio = dynamic(() => import("@/components/DiamagneticSupergridPowerStudio"), { ssr: false });
const G2OctonionicStudio = dynamic(() => import("@/components/G2OctonionicStudio"), { ssr: false });
const AzumayaBrauerStudio = dynamic(() => import("@/components/AzumayaBrauerStudio"), { ssr: false });
const CardyBoundaryCftStudio = dynamic(() => import("@/components/CardyBoundaryCftStudio"), { ssr: false });
const HydrideMegabarSupergridStudio = dynamic(() => import("@/components/HydrideMegabarSupergridStudio"), { ssr: false });
const Spin7CayleyStudio = dynamic(() => import("@/components/Spin7CayleyStudio"), { ssr: false });
const VoevodskyMotivicStudio = dynamic(() => import("@/components/VoevodskyMotivicStudio"), { ssr: false });
const TwistedKTheoryStudio = dynamic(() => import("@/components/TwistedKTheoryStudio"), { ssr: false });
const RydbergPolaritonSupergridStudio = dynamic(() => import("@/components/RydbergPolaritonSupergridStudio"), { ssr: false });
const UhlenbeckCompactnessStudio = dynamic(() => import("@/components/UhlenbeckCompactnessStudio"), { ssr: false });
const TaubesVortexStudio = dynamic(() => import("@/components/TaubesVortexStudio"), { ssr: false });
const GrothendieckTeichmullerStudio = dynamic(() => import("@/components/GrothendieckTeichmullerStudio"), { ssr: false });
const GeodynamoTurbulentStudio = dynamic(() => import("@/components/GeodynamoTurbulentStudio"), { ssr: false });
const YauTianDonaldsonStudio = dynamic(() => import("@/components/YauTianDonaldsonStudio"), { ssr: false });
const DeligneLusztigStudio = dynamic(() => import("@/components/DeligneLusztigStudio"), { ssr: false });
const AtiyahSegalTQFTStudio = dynamic(() => import("@/components/AtiyahSegalTQFTStudio"), { ssr: false });
const MantleWadsleyiteStudio = dynamic(() => import("@/components/MantleWadsleyiteStudio"), { ssr: false });
const SimpsonHodgeStudio = dynamic(() => import("@/components/SimpsonHodgeStudio"), { ssr: false });
const CannonThurstonStudio = dynamic(() => import("@/components/CannonThurstonStudio"), { ssr: false });
const WaldhausenKTheoryStudio = dynamic(() => import("@/components/WaldhausenKTheoryStudio"), { ssr: false });
const ULVZWaveguideStudio = dynamic(() => import("@/components/ULVZWaveguideStudio"), { ssr: false });
const LurieToposStudio = dynamic(() => import("@/components/LurieToposStudio"), { ssr: false });
const GRRBaumFultonStudio = dynamic(() => import("@/components/GRRBaumFultonStudio"), { ssr: false });
const KazhdanLusztigStudio = dynamic(() => import("@/components/KazhdanLusztigStudio"), { ssr: false });
const ICBSolidificationStudio = dynamic(() => import("@/components/ICBSolidificationStudio"), { ssr: false });
const KashiwaraMicrolocalStudio = dynamic(() => import("@/components/KashiwaraMicrolocalStudio").then((m) => m.KashiwaraMicrolocalStudio), { ssr: false });
const MacdonaldDAHAStudio = dynamic(() => import("@/components/MacdonaldDAHAStudio").then((m) => m.MacdonaldDAHAStudio), { ssr: false });
const GromovSymplecticStudio = dynamic(() => import("@/components/GromovSymplecticStudio").then((m) => m.GromovSymplecticStudio), { ssr: false });
const FLayerSlurryStudio = dynamic(() => import("@/components/FLayerSlurryStudio").then((m) => m.FLayerSlurryStudio), { ssr: false });
const FaltingsAlmostEtaleStudio = dynamic(() => import("@/components/FaltingsAlmostEtaleStudio").then((m) => m.FaltingsAlmostEtaleStudio), { ssr: false });
const BeilinsonBernsteinStudio = dynamic(() => import("@/components/BeilinsonBernsteinStudio").then((m) => m.BeilinsonBernsteinStudio), { ssr: false });
const ConnesKreimerStudio = dynamic(() => import("@/components/ConnesKreimerStudio").then((m) => m.ConnesKreimerStudio), { ssr: false });
const TangentCylinderJetStudio = dynamic(() => import("@/components/TangentCylinderJetStudio").then((m) => m.TangentCylinderJetStudio), { ssr: false });
const ScholzePerfectoidStudio = dynamic(() => import("@/components/ScholzePerfectoidStudio").then((m) => m.ScholzePerfectoidStudio), { ssr: false });
const BorcherdsMonsterMoonshineStudio = dynamic(() => import("@/components/BorcherdsKacMoodyMoonshineStudio").then((m) => m.BorcherdsMoonshineStudio), { ssr: false });
const KontsevichMotivesStudio = dynamic(() => import("@/components/KontsevichMotivesStudio").then((m) => m.KontsevichMotivesStudio), { ssr: false });
const InnermostInnerCoreStudio = dynamic(() => import("@/components/InnermostInnerCoreStudio").then((m) => m.InnermostInnerCoreStudio), { ssr: false });
const FarguesFontaineStudio = dynamic(() => import("@/components/FarguesFontaineStudio").then((m) => m.FarguesFontaineStudio), { ssr: false });
const VoevodskyBlochKatoStudio = dynamic(() => import("@/components/VoevodskyBlochKatoStudio").then((m) => m.VoevodskyBlochKatoStudio), { ssr: false });
const DonaldsonGaugeStudio = dynamic(() => import("@/components/DonaldsonGaugeStudio").then((m) => m.DonaldsonGaugeStudio), { ssr: false });
const CoupledDynasphereStudio = dynamic(() => import("@/components/CoupledDynasphereStudio").then((m) => m.CoupledDynasphereStudio), { ssr: false });
const GaitsgoryLanglandsStudio = dynamic(() => import("@/components/GaitsgoryLanglandsStudio").then((m) => m.GaitsgoryLanglandsStudio), { ssr: false });
const WilesModularityStudio = dynamic(() => import("@/components/WilesModularityStudio").then((m) => m.WilesModularityStudio), { ssr: false });
const AtiyahSingerIndexStudio = dynamic(() => import("@/components/AtiyahSingerIndexStudio").then((m) => m.AtiyahSingerIndexStudio), { ssr: false });
const GeomagneticFluxCapacitorStudio = dynamic(() => import("@/components/GeomagneticFluxCapacitorStudio").then((m) => m.GeomagneticFluxCapacitorStudio), { ssr: false });
const HirzebruchToddStudio = dynamic(() => import("@/components/HirzebruchToddStudio").then((m) => m.HirzebruchToddStudio), { ssr: false });
const WeilFrobeniusPurityStudio = dynamic(() => import("@/components/WeilFrobeniusPurityStudio").then((m) => m.WeilFrobeniusPurityStudio), { ssr: false });
const CyclicHomotopyStudio = dynamic(() => import("@/components/CyclicHomotopyStudio").then((m) => m.CyclicHomotopyStudio), { ssr: false });
const BirkelandElectrojetStudio = dynamic(() => import("@/components/BirkelandElectrojetStudio").then((m) => m.BirkelandElectrojetStudio), { ssr: false });
const GrothendieckConjecturesStudio = dynamic(() => import("@/components/GrothendieckConjecturesStudio").then((m) => m.GrothendieckConjecturesStudio), { ssr: false });
const HodgeDeligneStudio = dynamic(() => import("@/components/HodgeDeligneStudio").then((m) => m.HodgeDeligneStudio), { ssr: false });
const SerreTateLiftStudio = dynamic(() => import("@/components/SerreTateLiftStudio").then((m) => m.SerreTateLiftStudio), { ssr: false });
const SchumannCavityStudio = dynamic(() => import("@/components/SchumannCavityStudio").then((m) => m.SchumannCavityStudio), { ssr: false });
const TateShafarevichStudio = dynamic(() => import("@/components/TateShafarevichStudio").then((m) => m.TateShafarevichStudio), { ssr: false });
const BlochKatoTamagawaStudio = dynamic(() => import("@/components/BlochKatoTamagawaStudio").then((m) => m.BlochKatoTamagawaStudio), { ssr: false });
const FontaineMazurStudio = dynamic(() => import("@/components/FontaineMazurStudio").then((m) => m.FontaineMazurStudio), { ssr: false });
const PiezoSubductionStudio = dynamic(() => import("@/components/PiezoSubductionStudio").then((m) => m.PiezoSubductionStudio), { ssr: false });
const IharaGaloisBraidStudio = dynamic(() => import("@/components/IharaGaloisBraidStudio").then((m) => m.IharaGaloisBraidStudio), { ssr: false });
const ShimuraTaniyamaStudio = dynamic(() => import("@/components/ShimuraTaniyamaStudio").then((m) => m.ShimuraTaniyamaStudio), { ssr: false });
const StarkRegulatorStudio = dynamic(() => import("@/components/StarkRegulatorStudio").then((m) => m.StarkRegulatorStudio), { ssr: false });
const ThermohalineSupergridStudio = dynamic(() => import("@/components/ThermohalineSupergridStudio").then((m) => m.ThermohalineSupergridStudio), { ssr: false });
const MazurEisensteinStudio = dynamic(() => import("@/components/MazurEisensteinStudio").then((m) => m.MazurEisensteinStudio), { ssr: false });
const RibetLevelLoweringStudio = dynamic(() => import("@/components/RibetLevelLoweringStudio").then((m) => m.RibetLevelLoweringStudio), { ssr: false });
const IwasawaMainConjectureStudio = dynamic(() => import("@/components/IwasawaMainConjectureStudio").then((m) => m.IwasawaMainConjectureStudio), { ssr: false });
const StratosphericJetstreamStudio = dynamic(() => import("@/components/StratosphericJetstreamStudio").then((m) => m.StratosphericJetstreamStudio), { ssr: false });
const KatoEulerSystemStudio = dynamic(() => import("@/components/KatoEulerSystemStudio").then((m) => m.KatoEulerSystemStudio), { ssr: false });
const GrossZagierHeegnerStudio = dynamic(() => import("@/components/GrossZagierHeegnerStudio").then((m) => m.GrossZagierHeegnerStudio), { ssr: false });
const FaltingsMordellStudio = dynamic(() => import("@/components/FaltingsMordellStudio").then((m) => m.FaltingsMordellStudio), { ssr: false });
const MesosphericPlasmaStudio = dynamic(() => import("@/components/MesosphericPlasmaStudio").then((m) => m.MesosphericPlasmaStudio), { ssr: false });
const SzpiroAbcHeightStudio = dynamic(() => import("@/components/SzpiroAbcHeightStudio").then((m) => m.SzpiroAbcHeightStudio), { ssr: false });
const AndreOortShimuraStudio = dynamic(() => import("@/components/AndreOortShimuraStudio").then((m) => m.AndreOortShimuraStudio), { ssr: false });
const ArthurEndoscopyStudio = dynamic(() => import("@/components/ArthurEndoscopyStudio").then((m) => m.ArthurEndoscopyStudio), { ssr: false });
const ThermosphericDynamoStudio = dynamic(() => import("@/components/ThermosphericDynamoStudio").then((m) => m.ThermosphericDynamoStudio), { ssr: false });
const JacquetLanglandsStudio = dynamic(() => import("@/components/JacquetLanglandsStudio").then((m) => m.JacquetLanglandsStudio), { ssr: false });
const BeilinsonRegulatorStudio = dynamic(() => import("@/components/BeilinsonRegulatorStudio").then((m) => m.BeilinsonRegulatorStudio), { ssr: false });
const MilnorKTheoryStudio = dynamic(() => import("@/components/MilnorKTheoryStudio").then((m) => m.MilnorKTheoryStudio), { ssr: false });
const ExosphericGeocoronaStudio = dynamic(() => import("@/components/ExosphericGeocoronaStudio").then((m) => m.ExosphericGeocoronaStudio), { ssr: false });
const KollarBirkarStudio = dynamic(() => import("@/components/KollarBirkarStudio").then((m) => m.KollarBirkarStudio), { ssr: false });
const PerelmanWEntropyStudio = dynamic(() => import("@/components/PerelmanWEntropyStudio").then((m) => m.PerelmanWEntropyStudio), { ssr: false });
const KontsevichWallStudio = dynamic(() => import("@/components/KontsevichWallStudio").then((m) => m.KontsevichWallStudio), { ssr: false });
const VanAllenBeltStudio = dynamic(() => import("@/components/VanAllenBeltStudio").then((m) => m.VanAllenBeltStudio), { ssr: false });
const NakajimaQuiverStudio = dynamic(() => import("@/components/NakajimaQuiverStudio").then((m) => m.NakajimaQuiverStudio), { ssr: false });
const PandharipandeThomasStudio = dynamic(() => import("@/components/PandharipandeThomasStudio").then((m) => m.PandharipandeThomasStudio), { ssr: false });
const JoyceSongHallStudio = dynamic(() => import("@/components/JoyceSongHallStudio").then((m) => m.JoyceSongHallStudio), { ssr: false });
const RingCurrentAlfvenStudio = dynamic(() => import("@/components/RingCurrentAlfvenStudio").then((m) => m.RingCurrentAlfvenStudio), { ssr: false });
const MaulikOkounkovStudio = dynamic(() => import("@/components/MaulikOkounkovStudio").then((m) => m.MaulikOkounkovStudio), { ssr: false });
const BridgelandStabilityStudio = dynamic(() => import("@/components/BridgelandStabilityStudio").then((m) => m.BridgelandStabilityStudio), { ssr: false });
const GetzlerKapranovStudio = dynamic(() => import("@/components/GetzlerKapranovStudio").then((m) => m.GetzlerKapranovStudio), { ssr: false });
const MagnetotailPlasmoidStudio = dynamic(() => import("@/components/MagnetotailPlasmoidStudio").then((m) => m.MagnetotailPlasmoidStudio), { ssr: false });
const CostelloBvRenormStudio = dynamic(() => import("@/components/CostelloBvRenormStudio").then((m) => m.CostelloBvRenormStudio), { ssr: false });
const ShiftedSymplecticStudio = dynamic(() => import("@/components/ShiftedSymplecticStudio").then((m) => m.ShiftedSymplecticStudio), { ssr: false });
const GaitsgoryRozenblyumStudio = dynamic(() => import("@/components/GaitsgoryRozenblyumStudio").then((m) => m.GaitsgoryRozenblyumStudio), { ssr: false });
const MagnetopauseVortexStudio = dynamic(() => import("@/components/MagnetopauseVortexStudio").then((m) => m.MagnetopauseVortexStudio), { ssr: false });
const KapustinWittenStudio = dynamic(() => import("@/components/KapustinWittenStudio").then((m) => m.KapustinWittenStudio), { ssr: false });
const BenZviNadlerStudio = dynamic(() => import("@/components/BenZviNadlerStudio").then((m) => m.BenZviNadlerStudio), { ssr: false });
const KhovanovTangleStudio = dynamic(() => import("@/components/KhovanovTangleStudio").then((m) => m.KhovanovTangleStudio), { ssr: false });
const PolarCuspFunnelStudio = dynamic(() => import("@/components/PolarCuspFunnelStudio").then((m) => m.PolarCuspFunnelStudio), { ssr: false });
const WebsterKlrStudio = dynamic(() => import("@/components/WebsterKlrStudio").then((m) => m.WebsterKlrStudio), { ssr: false });
const SoergelBimoduleStudio = dynamic(() => import("@/components/SoergelBimoduleStudio").then((m) => m.SoergelBimoduleStudio), { ssr: false });
const ChuangRouquierStudio = dynamic(() => import("@/components/ChuangRouquierStudio").then((m) => m.ChuangRouquierStudio), { ssr: false });
const AuroralAkrMaserStudio = dynamic(() => import("@/components/AuroralAkrMaserStudio").then((m) => m.AuroralAkrMaserStudio), { ssr: false });
const LusztigCanonicalStudio = dynamic(() => import("@/components/LusztigCanonicalStudio").then((m) => m.LusztigCanonicalStudio), { ssr: false });
const KashiwaraCrystalStudio = dynamic(() => import("@/components/KashiwaraCrystalStudio").then((m) => m.KashiwaraCrystalStudio), { ssr: false });
const FominZelevinskyStudio = dynamic(() => import("@/components/FominZelevinskyStudio").then((m) => m.FominZelevinskyStudio), { ssr: false });
const AuroralElectrojetStudio = dynamic(() => import("@/components/AuroralElectrojetStudio").then((m) => m.AuroralElectrojetStudio), { ssr: false });
const KacMoodyAffineStudio = dynamic(() => import("@/components/KacMoodyAffineStudio").then((m) => m.KacMoodyAffineStudio), { ssr: false });
const FrenkelVoaStudio = dynamic(() => import("@/components/FrenkelVoaStudio").then((m) => m.FrenkelVoaStudio), { ssr: false });
const Wave77BorcherdsMoonshineStudio = dynamic(() => import("@/components/BorcherdsMoonshineStudio").then((m) => m.BorcherdsMoonshineStudio), { ssr: false });
const PlasmapauseWhistlerStudio = dynamic(() => import("@/components/PlasmapauseWhistlerStudio").then((m) => m.PlasmapauseWhistlerStudio), { ssr: false });
const ChiralDeRhamStudio = dynamic(() => import("@/components/ChiralDeRhamStudio").then((m) => m.ChiralDeRhamStudio), { ssr: false });
const BdChiralOperadStudio = dynamic(() => import("@/components/BdChiralOperadStudio").then((m) => m.BdChiralOperadStudio), { ssr: false });
const PolarWindOutflowStudio = dynamic(() => import("@/components/PolarWindOutflowStudio").then((m) => m.PolarWindOutflowStudio), { ssr: false });
const KapustinOrlovBModelStudio = dynamic(() => import("@/components/KapustinOrlovBModelStudio").then((m) => m.KapustinOrlovBModelStudio), { ssr: false });
const TelemanCohftStudio = dynamic(() => import("@/components/TelemanCohftStudio").then((m) => m.TelemanCohftStudio), { ssr: false });
const GiventalRMatrixStudio = dynamic(() => import("@/components/GiventalRMatrixStudio").then((m) => m.GiventalRMatrixStudio), { ssr: false });
const IonosphericAlfvenResonatorStudio = dynamic(() => import("@/components/IonosphericAlfvenResonatorStudio").then((m) => m.IonosphericAlfvenResonatorStudio), { ssr: false });
const DubrovinFrobeniusStudio = dynamic(() => import("@/components/DubrovinFrobeniusStudio").then((m) => m.DubrovinFrobeniusStudio), { ssr: false });
const OkounkovPandharipandeStudio = dynamic(() => import("@/components/OkounkovPandharipandeStudio").then((m) => m.OkounkovPandharipandeStudio), { ssr: false });
const MaulikNekovarStudio = dynamic(() => import("@/components/MaulikNekovarStudio").then((m) => m.MaulikNekovarStudio), { ssr: false });
const TelluricCurrentSupergridStudio = dynamic(() => import("@/components/TelluricCurrentSupergridStudio").then((m) => m.TelluricCurrentSupergridStudio), { ssr: false });
const KontsevichManinGwStudio = dynamic(() => import("@/components/KontsevichManinGwStudio").then((m) => m.KontsevichManinGwStudio), { ssr: false });
const BehrendFantechiStudio = dynamic(() => import("@/components/BehrendFantechiStudio").then((m) => m.BehrendFantechiStudio), { ssr: false });
const GraberPandharipandeStudio = dynamic(() => import("@/components/GraberPandharipandeStudio").then((m) => m.GraberPandharipandeStudio), { ssr: false });
const CmbCouplingSupergridStudio = dynamic(() => import("@/components/CmbCouplingSupergridStudio").then((m) => m.CmbCouplingSupergridStudio), { ssr: false });
const FultonPandharipandeStudio = dynamic(() => import("@/components/FultonPandharipandeStudio").then((m) => m.FultonPandharipandeStudio), { ssr: false });
const HarrisMorrisonStudio = dynamic(() => import("@/components/HarrisMorrisonStudio").then((m) => m.HarrisMorrisonStudio), { ssr: false });
const VakilMurphyStudio = dynamic(() => import("@/components/VakilMurphyStudio").then((m) => m.VakilMurphyStudio), { ssr: false });
const InnerCoreSuperrotationStudio = dynamic(() => import("@/components/InnerCoreSuperrotationStudio").then((m) => m.InnerCoreSuperrotationStudio), { ssr: false });
const KollarMoriBirationalStudio = dynamic(() => import("@/components/KollarMoriBirationalStudio").then((m) => m.KollarMoriBirationalStudio), { ssr: false });
const BchmFiniteGenStudio = dynamic(() => import("@/components/BchmFiniteGenStudio").then((m) => m.BchmFiniteGenStudio), { ssr: false });
const KawamataKltStudio = dynamic(() => import("@/components/KawamataKltStudio").then((m) => m.KawamataKltStudio), { ssr: false });
const LithoPiezoSupergridStudio = dynamic(() => import("@/components/LithoPiezoSupergridStudio").then((m) => m.LithoPiezoSupergridStudio), { ssr: false });
const MoriBendBreakStudio = dynamic(() => import("@/components/MoriBendBreakStudio").then((m) => m.MoriBendBreakStudio), { ssr: false });
const CampanaRcStudio = dynamic(() => import("@/components/CampanaRcStudio").then((m) => m.CampanaRcStudio), { ssr: false });
const DebarreFanoStudio = dynamic(() => import("@/components/DebarreFanoStudio").then((m) => m.DebarreFanoStudio), { ssr: false });
const AbyssalSalinitySupergridStudio = dynamic(() => import("@/components/AbyssalSalinitySupergridStudio").then((m) => m.AbyssalSalinitySupergridStudio), { ssr: false });
const IskovskikhManinStudio = dynamic(() => import("@/components/IskovskikhManinStudio").then((m) => m.IskovskikhManinStudio), { ssr: false });
const PukhlikovRigidityStudio = dynamic(() => import("@/components/PukhlikovRigidityStudio").then((m) => m.PukhlikovRigidityStudio), { ssr: false });
const CheltsovAlphaStudio = dynamic(() => import("@/components/CheltsovAlphaStudio").then((m) => m.CheltsovAlphaStudio), { ssr: false });
const SupercriticalBrineStudio = dynamic(() => import("@/components/SupercriticalBrineStudio").then((m) => m.SupercriticalBrineStudio), { ssr: false });
const FujitaOdakaDeltaStudio = dynamic(() => import("@/components/FujitaOdakaDeltaStudio").then((m) => m.FujitaOdakaDeltaStudio), { ssr: false });
const BlumLiuXuStudio = dynamic(() => import("@/components/BlumLiuXuStudio").then((m) => m.BlumLiuXuStudio), { ssr: false });
const DonaldsonFutakiStudio = dynamic(() => import("@/components/DonaldsonFutakiStudio").then((m) => m.DonaldsonFutakiStudio), { ssr: false });
const JetstreamKiteSupergridStudio = dynamic(() => import("@/components/JetstreamKiteSupergridStudio").then((m) => m.JetstreamKiteSupergridStudio), { ssr: false });
const ChenDonaldsonSunStudio = dynamic(() => import("@/components/ChenDonaldsonSunStudio").then((m) => m.ChenDonaldsonSunStudio), { ssr: false });
const TianMabuchiStudio = dynamic(() => import("@/components/TianMabuchiStudio").then((m) => m.TianMabuchiStudio), { ssr: false });
const BbjVariationalStudio = dynamic(() => import("@/components/BbjVariationalStudio").then((m) => m.BbjVariationalStudio), { ssr: false });
const NoctilucentIceSupergridStudio = dynamic(() => import("@/components/NoctilucentIceSupergridStudio").then((m) => m.NoctilucentIceSupergridStudio), { ssr: false });
const SzekelyhidiCalabiStudio = dynamic(() => import("@/components/SzekelyhidiCalabiStudio").then((m) => m.SzekelyhidiCalabiStudio), { ssr: false });
const PaulTianCmStudio = dynamic(() => import("@/components/PaulTianCmStudio").then((m) => m.PaulTianCmStudio), { ssr: false });
const LiXuVolumeStudio = dynamic(() => import("@/components/LiXuVolumeStudio").then((m) => m.LiXuVolumeStudio), { ssr: false });
const ThermosphericTidalStudio = dynamic(() => import("@/components/ThermosphericTidalStudio").then((m) => m.ThermosphericTidalStudio), { ssr: false });
const HeinSunTangentStudio = dynamic(() => import("@/components/HeinSunTangentStudio").then((m) => m.HeinSunTangentStudio), { ssr: false });
const LiuXuCubicStudio = dynamic(() => import("@/components/LiuXuCubicStudio").then((m) => m.LiuXuCubicStudio), { ssr: false });
const AbbasiFanoStudio = dynamic(() => import("@/components/AbbasiFanoStudio").then((m) => m.AbbasiFanoStudio), { ssr: false });
const LymanAlphaSupergridStudio = dynamic(() => import("@/components/LymanAlphaSupergridStudio").then((m) => m.LymanAlphaSupergridStudio), { ssr: false });
const ZhuangDestabilizationStudio = dynamic(() => import("@/components/ZhuangDestabilizationStudio").then((m) => m.ZhuangDestabilizationStudio), { ssr: false });
const XuZhuangFgStudio = dynamic(() => import("@/components/XuZhuangFgStudio").then((m) => m.XuZhuangFgStudio), { ssr: false });
const HalpernLeistnerStudio = dynamic(() => import("@/components/HalpernLeistnerStudio").then((m) => m.HalpernLeistnerStudio), { ssr: false });
const PlasmasheetReconnectionStudio = dynamic(() => import("@/components/PlasmasheetReconnectionStudio").then((m) => m.PlasmasheetReconnectionStudio), { ssr: false });
const BirkarBabStudio = dynamic(() => import("@/components/BirkarBabStudio"), { ssr: false });
const HmxAccStudio = dynamic(() => import("@/components/HmxAccStudio"), { ssr: false });
const BchmMmpStudio = dynamic(() => import("@/components/BchmMmpStudio"), { ssr: false });
const MagnetosheathCascadeStudio = dynamic(() => import("@/components/MagnetosheathCascadeStudio"), { ssr: false });
const ShokurovRcStudio = dynamic(() => import("@/components/ShokurovRcStudio"), { ssr: false });
const SiuPlurigeneraStudio = dynamic(() => import("@/components/SiuPlurigeneraStudio"), { ssr: false });
const KawamataBpfStudio = dynamic(() => import("@/components/KawamataBpfStudio"), { ssr: false });
const BowShockFermiStudio = dynamic(() => import("@/components/BowShockFermiStudio"), { ssr: false });
const MoriBendStudio = dynamic(() => import("@/components/MoriBendStudio"), { ssr: false });
const ReidPagodaStudio = dynamic(() => import("@/components/ReidPagodaStudio"), { ssr: false });
const CortiRigidityStudio = dynamic(() => import("@/components/CortiRigidityStudio"), { ssr: false });
const ForeshockWhistlerStudio = dynamic(() => import("@/components/ForeshockWhistlerStudio"), { ssr: false });
const SarkisovLinkStudio = dynamic(() => import("@/components/SarkisovLinkStudio"), { ssr: false });
const IskovskikhManinQuarticStudio = dynamic(() => import("@/components/IskovskikhManinStudio"), { ssr: false });
const ClemensGriffithsStudio = dynamic(() => import("@/components/ClemensGriffithsStudio"), { ssr: false });
const SolarWindIcmeStudio = dynamic(() => import("@/components/SolarWindIcmeStudio"), { ssr: false });
const ArtinMumfordStudio = dynamic(() => import("@/components/ArtinMumfordStudio"), { ssr: false });
const VoisinCh0Studio = dynamic(() => import("@/components/VoisinCh0Studio"), { ssr: false });
const CtPirutkaStudio = dynamic(() => import("@/components/CtPirutkaStudio"), { ssr: false });
const HeliopausePickupStudio = dynamic(() => import("@/components/HeliopausePickupStudio"), { ssr: false });
const SchreiederTorsionStudio = dynamic(() => import("@/components/SchreiederTorsionStudio"), { ssr: false });
const KtSpecializationStudio = dynamic(() => import("@/components/KtSpecializationStudio"), { ssr: false });
const NicaiseShinderStudio = dynamic(() => import("@/components/NicaiseShinderStudio"), { ssr: false });
const InterstellarBowWaveStudio = dynamic(() => import("@/components/InterstellarBowWaveStudio"), { ssr: false });
const KuznetsovHpdStudio = dynamic(() => import("@/components/KuznetsovHpdStudio"), { ssr: false });
const AddingtonThomasStudio = dynamic(() => import("@/components/AddingtonThomasStudio"), { ssr: false });
const HassettNlStudio = dynamic(() => import("@/components/HassettNlStudio"), { ssr: false });
const HeliotailLymanStudio = dynamic(() => import("@/components/HeliotailLymanStudio"), { ssr: false });
const BayerMacriStudio = dynamic(() => import("@/components/BayerMacriStudio"), { ssr: false });
const PpzK3Studio = dynamic(() => import("@/components/PpzK3Studio"), { ssr: false });
const DebarreGmStudio = dynamic(() => import("@/components/DebarreGmStudio"), { ssr: false });
const InterstellarDustLorentzStudio = dynamic(() => import("@/components/InterstellarDustLorentzStudio"), { ssr: false });
const OgradyHkStudio = dynamic(() => import("@/components/OgradyHkStudio"), { ssr: false });
const BbfFormStudio = dynamic(() => import("@/components/BbfFormStudio"), { ssr: false });
const MarkmanTorelliStudio = dynamic(() => import("@/components/MarkmanTorelliStudio"), { ssr: false });
const CosmicRayModulationStudio = dynamic(() => import("@/components/CosmicRayModulationStudio"), { ssr: false });
const VerbitskyTorelliStudio = dynamic(() => import("@/components/VerbitskyTorelliStudio"), { ssr: false });
const HuybrechtsMukaiStudio = dynamic(() => import("@/components/HuybrechtsMukaiStudio"), { ssr: false });
const YauCalabiStudio = dynamic(() => import("@/components/YauCalabiStudio"), { ssr: false });
const OortCloudLensingStudio = dynamic(() => import("@/components/OortCloudLensingStudio"), { ssr: false });
const PerelmanRicciFlowStudio = dynamic(() => import("@/components/PerelmanRicciFlowStudio"), { ssr: false });
const GromovWittenStudio = dynamic(() => import("@/components/GromovWittenStudio"), { ssr: false });
const QuillenDeterminantStudio = dynamic(() => import("@/components/QuillenDeterminantStudio"), { ssr: false });
const CoreMantleSeebeckStudio = dynamic(() => import("@/components/CoreMantleSeebeckStudio"), { ssr: false });
const KontsevichDeformationStudio = dynamic(() => import("@/components/KontsevichDeformationStudio"), { ssr: false });
const NovikovShubinStudio = dynamic(() => import("@/components/NovikovShubinStudio"), { ssr: false });
const ApsEtaFirewallStudio = dynamic(() => import("@/components/ApsEtaFirewallStudio"), { ssr: false });
const MagnetoAcousticSolitonStudio = dynamic(() => import("@/components/MagnetoAcousticSolitonStudio"), { ssr: false });
const LanglandsAutomorphicStudio = dynamic(() => import("@/components/LanglandsAutomorphicStudio"), { ssr: false });
const CalabiYauMirrorStudio = dynamic(() => import("@/components/CalabiYauMirrorStudio"), { ssr: false });
const ConnesSpectralStudio = dynamic(() => import("@/components/ConnesSpectralStudio"), { ssr: false });
const GravitationalPhononStudio = dynamic(() => import("@/components/GravitationalPhononStudio"), { ssr: false });
const FibonacciAnyonBraidingStudio = dynamic(() => import("@/components/FibonacciAnyonBraidingStudio"), { ssr: false });
const BggCategoryOStudio = dynamic(() => import("@/components/BggCategoryOStudio"), { ssr: false });
const CryogenicFluxQubitStudio = dynamic(() => import("@/components/CryogenicFluxQubitStudio"), { ssr: false });
const MajoranaZeroModePowerStudio = dynamic(() => import("@/components/MajoranaZeroModePowerStudio"), { ssr: false });
const MultiCloudClusterStudio = dynamic(() => import("@/components/MultiCloudClusterStudio"), { ssr: false });
const RevOpsPipelineStudio = dynamic(() => import("@/components/RevOpsPipelineStudio"), { ssr: false });
const RedBlueWarDrillStudio = dynamic(() => import("@/components/RedBlueWarDrillStudio"), { ssr: false });
const SocPlaybookStudio = dynamic(() => import("@/components/SocPlaybookStudio"), { ssr: false });
const BoardDossierStudio = dynamic(() => import("@/components/BoardDossierStudio"), { ssr: false });
const EbpfPolicyAndSoc2Studio = dynamic(() => import("@/components/EbpfPolicyAndSoc2Studio"), { ssr: false });
const EnterprisePlatformSuiteStudio = dynamic(() => import("@/components/EnterprisePlatformSuiteStudio"), { ssr: false });
const SeriesAScaleStudio = dynamic(() => import("@/components/SeriesAScaleStudio"), { ssr: false });
const GlobalScaleSyndicateStudio = dynamic(() => import("@/components/GlobalScaleSyndicateStudio"), { ssr: false });
import {
  PLATFORM_CAPABILITIES_COUNT,
  PLATFORM_VERSION,
  PLATFORM_WAVES_RANGE,
} from "@/lib/platform";

const tabs = [
  { id: "overview", label: "Overview", icon: LayoutDashboard },
  { id: "global-scale-syndicate", label: "Global CTI & Series A Syndicate", icon: Globe },
  { id: "series-a-scale", label: "Series A Scale & Sensor Mesh", icon: TrendingUp },
  { id: "enterprise-platform-suite", label: "Enterprise Pilot & D3FEND Suite", icon: ShieldCheck },
  { id: "ebpf-soc2-studio", label: "eBPF Policy & SOC 2 Bundle", icon: Cpu },
  { id: "board-dossier", label: "Board Security Dossier", icon: FileText },
  { id: "soc-playbooks", label: "SOC Playbooks & eBPF", icon: ShieldAlert },
  { id: "war-drill-arena", label: "Red vs Blue War Drill", icon: Swords },
  { id: "revops-pipeline", label: "Enterprise RevOps Pipeline", icon: TrendingUp },
  { id: "multicloud-cluster-ops", label: "Multi-Cloud Cluster Ops", icon: Server },
  { id: "kashiwara-schapira-microlocal", label: "Kashiwara Microlocal (Cap 191)", icon: Shield },
  { id: "macdonald-daha-polynomial", label: "Macdonald DAHA (Cap 192)", icon: Layers },
  { id: "gromov-eliashberg-symplectic", label: "Gromov Symplectic (Cap 193)", icon: Compass },
  { id: "planetary-f-layer-slurry-supergrid", label: "F-Layer Slurry (Option B W57)", icon: Flame },
  { id: "faltings-almost-etale", label: "Faltings Almost Étale (Cap 194)", icon: Shield },
  { id: "beilinson-bernstein-localization", label: "Beilinson-Bernstein (Cap 195)", icon: Layers },
  { id: "connes-kreimer-hopf", label: "Connes-Kreimer Hopf (Cap 196)", icon: Compass },
  { id: "planetary-outer-core-tangent-cylinder-jet", label: "Tangent Cylinder Jet (Option B W58)", icon: Radio },
  { id: "scholze-perfectoid-spaces", label: "Scholze Perfectoid (Cap 197)", icon: Shield },
  { id: "borcherds-kac-moody-moonshine", label: "Borcherds Moonshine (Cap 198)", icon: Cpu },
  { id: "kontsevich-noncommutative-motives", label: "Kontsevich Motives (Cap 199)", icon: Layers },
  { id: "planetary-innermost-inner-core-anisotropy", label: "Innermost Inner Core (Option B W59)", icon: Radio },
  { id: "fargues-fontaine-curve", label: "Fargues-Fontaine (Cap 200)", icon: Layers },
  { id: "voevodsky-bloch-kato", label: "Voevodsky Bloch-Kato (Cap 201)", icon: GitFork },
  { id: "donaldson-gauge-moduli", label: "Donaldson Moduli (Cap 202)", icon: Box },
  { id: "planetary-coupled-dynasphere-resonance", label: "Coupled Dynasphere (Option B W60)", icon: Globe },
  { id: "gaitsgory-categorical-langlands", label: "Gaitsgory Langlands (Cap 203)", icon: Sparkles },
  { id: "wiles-taylor-modularity-lifting", label: "Wiles-Taylor R=T (Cap 204)", icon: KeyRound },
  { id: "atiyah-singer-index-heat-kernel", label: "Atiyah-Singer Index (Cap 205)", icon: Flame },
  { id: "planetary-geomagnetic-reversal-flux-capacitor", label: "Geomagnetic Flux (Option B W61)", icon: Compass },
  { id: "hirzebruch-riemann-roch", label: "Hirzebruch HRR (Cap 206)", icon: Layers },
  { id: "weil-conjectures-purity", label: "Weil Purity (Cap 207)", icon: Binary },
  { id: "kontsevich-cyclic-homotopy", label: "Cyclic Homotopy (Cap 208)", icon: InfinityIcon },
  { id: "planetary-birkeland-auroral-electrojet", label: "Birkeland Electrojet (Option B W62)", icon: Orbit },
  { id: "grothendieck-standard-conjectures", label: "Grothendieck Cycles (Cap 209)", icon: Layers },
  { id: "hodge-deligne-mixed-motives", label: "Hodge-Deligne (Cap 210)", icon: GitBranch },
  { id: "serre-tate-canonical-lift", label: "Serre-Tate Lift (Cap 211)", icon: Cpu },
  { id: "planetary-telluric-schumann-cavity", label: "Schumann Cavity (Option B W63)", icon: Waves },
  { id: "tate-shafarevich-selmer", label: "Tate-Shafarevich (Cap 212)", icon: Scale },
  { id: "bloch-kato-tamagawa", label: "Bloch-Kato Tamagawa (Cap 213)", icon: Award },
  { id: "fontaine-mazur-geometricity", label: "Fontaine-Mazur (Cap 214)", icon: KeyRound },
  { id: "planetary-piezoelectric-tectonic-subduction", label: "Piezo Subduction (Option B W64)", icon: Mountain },
  { id: "ihara-galois-braid", label: "Ihara Galois Braid (Cap 215)", icon: GitBranch },
  { id: "shimura-taniyama-modular", label: "Shimura-Taniyama (Cap 216)", icon: Compass },
  { id: "stark-regulator-values", label: "Stark Regulator (Cap 217)", icon: Flame },
  { id: "planetary-oceanic-thermohaline", label: "Thermohaline Grid (Option B W65)", icon: Waves },
  { id: "mazur-eisenstein-torsion", label: "Mazur Eisenstein (Cap 218)", icon: GitBranch },
  { id: "ribet-level-lowering", label: "Ribet Level-Lowering (Cap 219)", icon: Compass },
  { id: "iwasawa-main-conjecture", label: "Iwasawa Conjecture (Cap 220)", icon: Flame },
  { id: "planetary-stratospheric-jetstream", label: "Jetstream Grid (Option B W66)", icon: Waves },
  { id: "kato-euler-system", label: "Kato Euler System (Cap 221)", icon: GitBranch },
  { id: "gross-zagier-heegner", label: "Gross-Zagier Height (Cap 222)", icon: Compass },
  { id: "faltings-mordell-finiteness", label: "Faltings Mordell (Cap 223)", icon: Flame },
  { id: "planetary-mesospheric-plasma", label: "Mesospheric Plasma (Option B W67)", icon: Sparkles },
  { id: "szpiro-abc-height", label: "Szpiro ABC Height (Cap 224)", icon: GitBranch },
  { id: "andre-oort-shimura", label: "Andre-Oort Shimura (Cap 225)", icon: Compass },
  { id: "langlands-arthur-trace", label: "Arthur Endoscopy (Cap 226)", icon: Flame },
  { id: "planetary-thermospheric-dynamo", label: "Thermospheric Dynamo (Option B W68)", icon: Radio },
  { id: "jacquet-langlands-quaternion", label: "Jacquet-Langlands (Cap 227)", icon: GitBranch },
  { id: "beilinson-deligne-regulator", label: "Beilinson Regulator (Cap 228)", icon: Compass },
  { id: "milnor-norm-residue", label: "Milnor K-Theory (Cap 229)", icon: Flame },
  { id: "planetary-exospheric-geocorona", label: "Exospheric Geocorona (Option B W69)", icon: Globe },
  { id: "kollar-birkar-mmp", label: "Kollar-Birkar MMP (Cap 230)", icon: GitBranch },
  { id: "perelman-w-entropy", label: "Perelman W-Entropy (Cap 231)", icon: Compass },
  { id: "kontsevich-wall-crossing", label: "Kontsevich Wall (Cap 232)", icon: Flame },
  { id: "planetary-van-allen-belt", label: "Van Allen Belt (Option B W70)", icon: Atom },
  { id: "nakajima-quiver-yangian", label: "Nakajima Quiver (Cap 233)", icon: GitBranch },
  { id: "pandharipande-thomas-bps", label: "Pandharipande-Thomas (Cap 234)", icon: Compass },
  { id: "joyce-song-hall", label: "Joyce-Song Hall (Cap 235)", icon: Flame },
  { id: "planetary-ring-current", label: "Ring-Current Alfvén (Option B W71)", icon: Atom },
  { id: "maulik-okounkov-qc", label: "Maulik-Okounkov QC (Cap 236)", icon: GitBranch },
  { id: "bridgeland-stability", label: "Bridgeland Stability (Cap 237)", icon: Compass },
  { id: "getzler-kapranov-operad", label: "Getzler-Kapranov Operad (Cap 238)", icon: Flame },
  { id: "planetary-magnetotail", label: "Magnetotail Plasmoid (Option B W72)", icon: Atom },
  { id: "costello-bv-renorm", label: "Costello BV Renorm (Cap 239)", icon: GitBranch },
  { id: "ptvv-shifted-symplectic", label: "PTVV Shifted Symplectic (Cap 240)", icon: Compass },
  { id: "gaitsgory-rozenblyum-dag", label: "Gaitsgory-Rozenblyum DAG (Cap 241)", icon: Flame },
  { id: "planetary-magnetopause", label: "Magnetopause KH (Option B W73)", icon: Atom },
  { id: "kapustin-witten-sduality", label: "Kapustin-Witten S-Duality (Cap 242)", icon: GitBranch },
  { id: "ben-zvi-nadler-betti", label: "Ben-Zvi-Nadler Betti (Cap 243)", icon: Compass },
  { id: "khovanov-barnatan-tangle", label: "Khovanov-Bar-Natan Tangle (Cap 244)", icon: Flame },
  { id: "planetary-polar-cusp", label: "Polar Cusp Funnel (Option B W74)", icon: Atom },
  { id: "webster-klr-cat", label: "Webster KLR Cat (Cap 245)", icon: GitBranch },
  { id: "elias-williamson-soergel", label: "Soergel Bimodules (Cap 246)", icon: Compass },
  { id: "chuang-rouquier-sl2", label: "Chuang-Rouquier sl2 (Cap 247)", icon: Flame },
  { id: "planetary-akr-maser", label: "Auroral AKR Maser (Option B W75)", icon: Atom },
  { id: "lusztig-canonical-basis", label: "Lusztig Canonical (Cap 248)", icon: GitBranch },
  { id: "kashiwara-crystal-graph", label: "Kashiwara Crystal (Cap 249)", icon: Compass },
  { id: "fomin-zelevinsky-cluster", label: "Fomin-Zelevinsky (Cap 250)", icon: Flame },
  { id: "planetary-electrojet", label: "Auroral Electrojet (Option B W76)", icon: Atom },
  { id: "kac-moody-affine", label: "Kac-Moody Affine (Cap 251)", icon: GitBranch },
  { id: "frenkel-voa-chiral", label: "Frenkel-Ben-Zvi VOA (Cap 252)", icon: Compass },
  { id: "borcherds-moonshine", label: "Borcherds Moonshine (Cap 253)", icon: Flame },
  { id: "planetary-plasmapause", label: "Plasmapause Whistler (Option B W77)", icon: Atom },
  { id: "chiral-de-rham", label: "Chiral de Rham Sheaf (Cap 254)", icon: ShieldCheck },
  { id: "bd-chiral-operad", label: "BD Chiral Operad (Cap 255)", icon: Cpu },
  { id: "costello-bv-renorm", label: "Costello BV Renorm (Cap 256)", icon: Flame },
  { id: "planetary-polar-wind", label: "Polar Wind Outflow (Option B W78)", icon: Atom },
  { id: "kapustin-orlov", label: "Kapustin-Orlov B-Model (Cap 257)", icon: ShieldCheck },
  { id: "teleman-cohft", label: "Teleman CohFT (Cap 258)", icon: Cpu },
  { id: "givental-r-matrix", label: "Givental R-Matrix (Cap 259)", icon: Flame },
  { id: "planetary-iar", label: "Ionospheric Alfven (Option B W79)", icon: Atom },
  { id: "dubrovin-frobenius", label: "Dubrovin Frobenius (Cap 260)", icon: ShieldCheck },
  { id: "okounkov-pandharipande", label: "Okounkov-Pandharipande (Cap 261)", icon: Cpu },
  { id: "maulik-nekovar", label: "Maulik-Nekovar DT/PT (Cap 262)", icon: Flame },
  { id: "planetary-telluric", label: "Telluric Current (Option B W80)", icon: Atom },
  { id: "kontsevich-manin", label: "Kontsevich-Manin GW (Cap 263)", icon: ShieldCheck },
  { id: "behrend-fantechi", label: "Behrend-Fantechi Cycle (Cap 264)", icon: Cpu },
  { id: "graber-pandharipande", label: "Graber-Pandharipande (Cap 265)", icon: Flame },
  { id: "planetary-cmb-coupling", label: "CMB Coupling (Option B W81)", icon: Atom },
  { id: "fulton-pandharipande", label: "Fulton-Pandharipande (Cap 266)", icon: ShieldCheck },
  { id: "harris-morrison", label: "Harris-Morrison Moduli (Cap 267)", icon: Cpu },
  { id: "vakil-murphy", label: "Vakil Murphy's Law (Cap 268)", icon: Flame },
  { id: "planetary-inner-core-rot", label: "Inner Core Rot (Option B W82)", icon: Atom },
  { id: "kollar-mori", label: "Kollar-Mori MMP (Cap 269)", icon: ShieldCheck },
  { id: "bchm-mmp", label: "BCHM Finite Gen (Cap 270)", icon: Cpu },
  { id: "kawamata-klt", label: "Kawamata KLT (Cap 271)", icon: Flame },
  { id: "planetary-litho-piezo", label: "Litho Piezo (Option B W83)", icon: Atom },
  { id: "mori-bend-break", label: "Mori Bend-and-Break (Cap 272)", icon: ShieldCheck },
  { id: "campana-rc", label: "Campana RC (Cap 273)", icon: Cpu },
  { id: "debarre-fano", label: "Debarre Fano (Cap 274)", icon: Flame },
  { id: "planetary-abyssal-salinity", label: "Abyssal Salinity (Option B W84)", icon: Atom },
  { id: "iskovskikh-manin", label: "Iskovskikh-Manin (Cap 275)", icon: ShieldCheck },
  { id: "pukhlikov-rigidity", label: "Pukhlikov Rigidity (Cap 276)", icon: Cpu },
  { id: "cheltsov-alpha", label: "Cheltsov Alpha (Cap 277)", icon: Flame },
  { id: "planetary-supercritical-brine", label: "Supercritical Brine (Option B W85)", icon: Atom },
  { id: "fujita-odaka", label: "Fujita-Odaka Delta (Cap 278)", icon: ShieldCheck },
  { id: "blum-liu-xu", label: "Blum-Liu-Xu K-Moduli (Cap 279)", icon: Cpu },
  { id: "donaldson-futaki", label: "Donaldson-Futaki DF (Cap 280)", icon: Flame },
  { id: "planetary-jetstream-kite", label: "Jetstream Kite (Option B W86)", icon: Atom },
  { id: "chen-donaldson-sun", label: "Chen-Donaldson-Sun (Cap 281)", icon: ShieldCheck },
  { id: "tian-mabuchi", label: "Tian-Mabuchi K-Energy (Cap 282)", icon: Cpu },
  { id: "bbj-variational", label: "BBJ Variational (Cap 283)", icon: Flame },
  { id: "planetary-noctilucent-ice", label: "Noctilucent Ice (Option B W87)", icon: Atom },
  { id: "szekelyhidi-calabi", label: "Szekelyhidi Calabi (Cap 284)", icon: ShieldCheck },
  { id: "paul-tian-cm", label: "Paul-Tian CM (Cap 285)", icon: Cpu },
  { id: "li-xu-volume", label: "Li-Xu Volume (Cap 286)", icon: Flame },
  { id: "planetary-thermospheric-tidal", label: "Thermospheric Tidal (Option B W88)", icon: Atom },
  { id: "hein-sun", label: "Hein-Sun Tangent (Cap 287)", icon: ShieldCheck },
  { id: "liu-xu-cubic", label: "Liu-Xu Cubic (Cap 288)", icon: Cpu },
  { id: "abbasi-fano", label: "Abbasi Fano (Cap 289)", icon: Flame },
  { id: "planetary-lyman-alpha", label: "Lyman-Alpha (Option B W89)", icon: Atom },
  { id: "zhuang-destabilization", label: "Zhuang Destabilization (Cap 290)", icon: ShieldCheck },
  { id: "xu-zhuang-fg", label: "Xu-Zhuang FG (Cap 291)", icon: Cpu },
  { id: "halpern-leistner", label: "Halpern-Leistner Theta (Cap 292)", icon: Flame },
  { id: "planetary-plasmasheet", label: "Plasmasheet (Option B W90)", icon: Atom },
  { id: "birkar-bab", label: "Birkar BAB (Cap 293)", icon: ShieldCheck },
  { id: "hmx-acc", label: "HMX ACC LCT (Cap 294)", icon: Cpu },
  { id: "bchm-mmp", label: "BCHM MMP (Cap 295)", icon: Flame },
  { id: "planetary-magnetosheath", label: "Magnetosheath (Option B W91)", icon: Atom },
  { id: "shokurov-rc", label: "Shokurov RC (Cap 296)", icon: ShieldCheck },
  { id: "siu-plurigenera", label: "Siu Plurigenera (Cap 297)", icon: Cpu },
  { id: "kawamata-bpf", label: "Kawamata BPF (Cap 298)", icon: Flame },
  { id: "planetary-bowshock", label: "Bow Shock Fermi (Option B W92)", icon: Atom },
  { id: "mori-bend", label: "Mori Bend-Break (Cap 299)", icon: ShieldCheck },
  { id: "reid-pagoda", label: "Reid Pagoda (Cap 300)", icon: Cpu },
  { id: "corti-rigidity", label: "Corti Rigidity (Cap 301)", icon: Flame },
  { id: "planetary-foreshock", label: "Foreshock Whistler (Option B W93)", icon: Atom },
  { id: "sarkisov-link", label: "Sarkisov Link (Cap 302)", icon: ShieldCheck },
  { id: "iskovskikh-manin", label: "Iskovskikh-Manin (Cap 303)", icon: Cpu },
  { id: "clemens-griffiths", label: "Clemens-Griffiths (Cap 304)", icon: Flame },
  { id: "planetary-icme", label: "Solar Wind ICME (Option B W94)", icon: Atom },
  { id: "artin-mumford", label: "Artin-Mumford (Cap 305)", icon: ShieldCheck },
  { id: "voisin-ch0", label: "Voisin CH0 (Cap 306)", icon: Cpu },
  { id: "ct-pirutka", label: "CT-Pirutka (Cap 307)", icon: Flame },
  { id: "planetary-heliopause", label: "Heliopause Pickup (Option B W95)", icon: Atom },
  { id: "schreieder-torsion", label: "Schreieder Torsion (Cap 308)", icon: ShieldCheck },
  { id: "kt-specialization", label: "KT Specialization (Cap 309)", icon: Cpu },
  { id: "nicaise-shinder", label: "Nicaise-Shinder (Cap 310)", icon: Flame },
  { id: "planetary-bowwave", label: "Bow Wave Plasma (Option B W96)", icon: Atom },
  { id: "kuznetsov-hpd", label: "Kuznetsov HPD (Cap 311)", icon: ShieldCheck },
  { id: "addington-thomas", label: "Addington-Thomas (Cap 312)", icon: Cpu },
  { id: "hassett-nl", label: "Hassett NL (Cap 313)", icon: Flame },
  { id: "planetary-heliotail", label: "Heliotail Lyman (Option B W97)", icon: Atom },
  { id: "bayer-macri", label: "Bayer-Macri (Cap 314)", icon: ShieldCheck },
  { id: "ppz-k3", label: "PPZ K3 Cat (Cap 315)", icon: Cpu },
  { id: "debarre-gm", label: "Debarre GM (Cap 316)", icon: Flame },
  { id: "planetary-dust-lorentz", label: "Dust Lorentz (Option B W98)", icon: Atom },
  { id: "ogrady-hk", label: "O'Grady HK (Cap 317)", icon: ShieldCheck },
  { id: "bbf-form", label: "BBF Form (Cap 318)", icon: Cpu },
  { id: "markman-torelli", label: "Markman Torelli (Cap 319)", icon: Flame },
  { id: "planetary-cosmic-ray", label: "Cosmic Ray GCR (Option B W99)", icon: Atom },
  { id: "verbitsky-torelli", label: "Verbitsky Torelli (Cap 320)", icon: ShieldCheck },
  { id: "huybrechts-mukai", label: "Huybrechts Mukai (Cap 321)", icon: Cpu },
  { id: "yau-calabi", label: "Yau Calabi-Yau (Cap 322)", icon: Flame },
  { id: "planetary-oort-lens", label: "Oort Cloud SGL (Option B W100)", icon: Atom },
  { id: "lurie-higher-topos-spectral", label: "Lurie Spectral (Cap 188)", icon: Layers },
  { id: "grr-baum-fulton-macpherson", label: "GRR Baum-Fulton (Cap 189)", icon: Shield },
  { id: "kazhdan-lusztig-hecke", label: "Kazhdan-Lusztig (Cap 190)", icon: Compass },
  { id: "icb-dendritic-solidification-supergrid", label: "ICB Solidification (Option B W56)", icon: Flame },
  { id: "simpson-nonabelian-hodge", label: "Simpson Hodge (Cap 185)", icon: Layers },
  { id: "cannon-thurston-hyperbolic", label: "Cannon-Thurston (Cap 186)", icon: Compass },
  { id: "waldhausen-algebraic-k", label: "Waldhausen K-Theory (Cap 187)", icon: Shield },
  { id: "ulvz-magneto-thermal-waveguide-supergrid", label: "ULVZ Waveguide (Option B W55)", icon: Zap },
  { id: "yau-tian-donaldson-k-stability", label: "YTD K-Stability (Cap 182)", icon: Shield },
  { id: "deligne-lusztig-character", label: "Deligne-Lusztig (Cap 183)", icon: Layers },
  { id: "atiyah-segal-tqft", label: "Atiyah-Segal TQFT (Cap 184)", icon: Compass },
  { id: "mantle-transition-zone-wadsleyite-supergrid", label: "Mantle Wadsleyite (Option B W54)", icon: Activity },
  { id: "uhlenbeck-gauge-compactness", label: "Uhlenbeck Compactness (Cap 179)", icon: Shield },
  { id: "taubes-vortex-sw", label: "Taubes Vortices (Cap 180)", icon: Waves },
  { id: "grothendieck-teichmuller-galois", label: "Grothendieck-Teichmuller (Cap 181)", icon: Network },
  { id: "geodynamo-helical-turbulent-supergrid", label: "Geodynamo Turbulent (Option B W53)", icon: Compass },
  { id: "perelman-ricci-flow", label: "Perelman Ricci Flow (Cap 176)", icon: Activity },
  { id: "gromov-witten-cohomology", label: "Gromov-Witten Barrier (Cap 177)", icon: Binary },
  { id: "quillen-determinant", label: "Quillen Determinant (Cap 178)", icon: Compass },
  { id: "core-mantle-seebeck-supergrid", label: "Core-Mantle Seebeck (Option B W52)", icon: Flame },
  { id: "kontsevich-deformation", label: "Kontsevich Deformation (Cap 173)", icon: Shield },
  { id: "novikov-shubin", label: "Novikov-Shubin Barrier (Cap 174)", icon: Binary },
  { id: "aps-eta-firewall", label: "APS Eta Firewall (Cap 175)", icon: Compass },
  { id: "magneto-acoustic-soliton-supergrid", label: "Magneto-Acoustic Soliton (Option B W51)", icon: Activity },
  { id: "langlands-automorphic", label: "Langlands Automorphic (Cap 170)", icon: Binary },
  { id: "calabi-yau-mirror", label: "Calabi-Yau Mirror (Cap 171)", icon: Layers },
  { id: "connes-spectral-geometry", label: "Connes Spectral Armor (Cap 172)", icon: Compass },
  { id: "gravitational-phonon-lattice", label: "Gravitational Phonon (Option B W50)", icon: Activity },
  { id: "spin7-cayley-shield", label: "Spin(7) Cayley Shield (Cap 167)", icon: Shield },
  { id: "voevodsky-motivic-shield", label: "Voevodsky Motivic Shield (Cap 168)", icon: Binary },
  { id: "twisted-k-theory", label: "Twisted K-Theory (Cap 169)", icon: Flame },
  { id: "rydberg-polariton-supergrid", label: "Rydberg Polariton (Option B W49)", icon: Zap },
  { id: "g2-octonionic-shield", label: "G₂ Octonionic Shield (Cap 164)", icon: Shield },
  { id: "azumaya-brauer-shield", label: "Azumaya-Brauer Shield (Cap 165)", icon: Binary },
  { id: "cardy-boundary-cft", label: "Cardy Boundary CFT (Cap 166)", icon: Flame },
  { id: "hydride-megabar-supergrid", label: "Hydride Megabar (Option B W48)", icon: Zap },
  { id: "fibonacci-anyon-braiding", label: "Fibonacci Anyon (Cap 161)", icon: Cpu },
  { id: "bgg-category-o-shield", label: "BGG Category O Shield (Cap 162)", icon: Layers },
  { id: "cryogenic-flux-qubit", label: "Cryogenic Flux Qubit (Cap 163)", icon: Activity },
  { id: "majorana-supergrid-power", label: "Majorana Supergrid (Option B)", icon: Zap },
  { id: "seiberg-witten-monopole", label: "Seiberg-Witten (Cap 158)", icon: ShieldCheck },
  { id: "heegaard-floer-bordered", label: "Heegaard Floer (Cap 159)", icon: Activity },
  { id: "geometric-satake-affine", label: "Geometric Satake (Cap 160)", icon: Layers },
  { id: "room-temp-diamagnetic-supergrid", label: "Diamagnetic Supergrid (Option B)", icon: Zap },
  { id: "donaldson-thomas-sheaf", label: "Donaldson-Thomas (Cap 155)", icon: ShieldCheck },
  { id: "floer-novikov-gradient", label: "Floer-Novikov (Cap 156)", icon: Activity },
  { id: "beilinson-drinfeld-chiral", label: "Beilinson-Drinfeld (Cap 157)", icon: GitBranch },
  { id: "majorana-zero-supergrid", label: "Majorana Zero-Mode (Option B W45)", icon: Zap },
  { id: "khovanov-foam-cobordism", label: "Khovanov Foam (Cap 152)", icon: Orbit },
  { id: "derived-spectral-scheme", label: "Spectral Scheme (Cap 153)", icon: Layers },
  { id: "quantum-gromov-witten", label: "Quantum Cohomology (Cap 154)", icon: InfinityIcon },
  { id: "weyl-chiral-supergrid", label: "Weyl Supergrid (Option B)", icon: Zap },
  { id: "cluster-algebra-associahedron", label: "Cluster Associahedron (Cap 149)", icon: Hexagon },
  { id: "kashiwara-quantum-affine-yangian", label: "Quantum Yangian (Cap 150)", icon: GitBranch },
  { id: "infinity-topos-lurie-cobordism", label: "Infinity Cobordism (Cap 151)", icon: InfinityIcon },
  { id: "altermagnetic-magnon-supergrid", label: "Altermagnetic Supergrid (Option B)", icon: Zap },
  { id: "chromatic-homotopy-morava", label: "Chromatic Morava (Cap 146)", icon: Layers },
  { id: "symplectic-fukaya-floer", label: "Fukaya Floer (Cap 147)", icon: InfinityIcon },
  { id: "operadic-bv-bar-cobar", label: "Operadic Koszul (Cap 148)", icon: GitMerge },
  { id: "kagome-chern-supergrid", label: "Kagome Supergrid (Option B)", icon: Zap },
  { id: "hitchin-moduli-hyperkahler", label: "Hitchin Moduli (Cap 143)", icon: Compass },
  { id: "geometric-satake-kashiwara", label: "Geometric Satake (Cap 144)", icon: Layers },
  { id: "homotopy-type-univalence", label: "HoTT Univalence (Cap 145)", icon: Box },
  { id: "twisted-bilayer-supergrid", label: "Andreev Supergrid (Option B)", icon: Zap },
  { id: "factorization-homology-tft", label: "Factorization Homology (Cap 140)", icon: Layers },
  { id: "condensed-liquid-mathematics", label: "Condensed Mathematics (Cap 141)", icon: Shield },
  { id: "derived-shifted-symplectic", label: "Derived Shifted Symplectic (Cap 142)", icon: Activity },
  { id: "quantum-thermoelectric-power", label: "Quantum Ratchet Grid (Option B)", icon: Zap },
  { id: "topos-grothendieck-firewall", label: "Grothendieck Topos (Cap 137)", icon: Layers },
  { id: "motivic-galois-cohomology", label: "Motivic Galois (Cap 138)", icon: GitBranch },
  { id: "resurgence-transseries-shield", label: "Resurgence Transseries (Cap 139)", icon: Activity },
  { id: "berry-curvature-power", label: "Berry-Curvature Grid (Option B)", icon: Zap },
  { id: "subfactor-jones-planars", label: "Subfactor Jones (Cap 134)", icon: Layers },
  { id: "bv-brst-cohomology", label: "BV-BRST Cohomology (Cap 135)", icon: Shield },
  { id: "adic-p-adic-holography", label: "p-Adic Holography (Cap 136)", icon: GitBranch },
  { id: "spin-caloritronic-power", label: "Spin-Caloritronic Grid (Option B)", icon: Zap },
  { id: "mera-tensor-renorm", label: "MERA Tensor RG (Cap 131)", icon: Network },
  { id: "algebraic-qft-haag", label: "AQFT Haag-Kastler (Cap 132)", icon: Shield },
  { id: "skyrmion-instanton-qcd", label: "BPST Instanton Shield (Cap 133)", icon: Orbit },
  { id: "time-crystal-power", label: "Time-Crystal Grid (Option B)", icon: Zap },
  { id: "matrix-bfss-fuzzball", label: "BFSS Matrix Fuzzball (Cap 128)", icon: Layers },
  { id: "cft-defect-bcft", label: "BCFT g-Theorem (Cap 129)", icon: Shield },
  { id: "entanglement-wedge-cross", label: "Entanglement Wedge E_W (Cap 130)", icon: GitBranch },
  { id: "bloch-schwinger-power", label: "Floquet-Bloch Grid (Option B)", icon: Zap },
  { id: "jt-wormhole-matrix", label: "JT Wormhole Matrix (Cap 125)", icon: Orbit },
  { id: "ds-static-patch", label: "dS Static Patch (Cap 126)", icon: Compass },
  { id: "higher-form-twogroup", label: "2-Group Higher-Form (Cap 127)", icon: Network },
  { id: "unruh-rindler-power", label: "Unruh-Rindler Grid (Option B)", icon: Flame },
  { id: "complexity-holography", label: "Complexity CA/CV (Cap 122)", icon: Layers },
  { id: "carrollian-holography", label: "Carrollian Shield (Cap 123)", icon: Compass },
  { id: "modular-bootstrap", label: "Modular Bootstrap (Cap 124)", icon: Scale },
  { id: "casimir-sagnac-power", label: "Casimir-Sagnac Grid (Option B)", icon: Radio },
  { id: "swampland-wgc", label: "Swampland WGC (Cap 119)", icon: Compass },
  { id: "syk-chaos-guard", label: "SYK Chaos Guard (Cap 120)", icon: Activity },
  { id: "tmf-cohomology", label: "TMF Cohomology (Cap 121)", icon: Layers },
  { id: "ergosphere-spin-power", label: "Ergosphere Power (Option B)", icon: Zap },
  { id: "celestial-holography", label: "Celestial w1+inf (Cap 116)", icon: Orbit },
  { id: "non-invertible-symtft", label: "SymTFT Defects (Cap 117)", icon: Layers },
  { id: "conformal-bootstrap", label: "Bootstrap SDP (Cap 118)", icon: Scale },
  { id: "axion-haloscope-power", label: "Axion Haloscope (Option B)", icon: Atom },
  { id: "chern-simons-tqft", label: "Chern-Simons TQFT (Cap 113)", icon: Layers },
  { id: "quantum-extremal-island", label: "QES Island Page Curve (Cap 114)", icon: Atom },
  { id: "geometric-langlands", label: "Langlands S-Duality (Cap 115)", icon: Network },
  { id: "alcubierre-lentz-warp", label: "Lentz Soliton Warp (Option B)", icon: Rocket },
  { id: "amplituhedron-scattering", label: "Amplituhedron Matrix (Cap 110)", icon: Layers },
  { id: "twistor-holonomy", label: "Twistor Holonomy (Cap 111)", icon: Compass },
  { id: "causal-set-lattice", label: "Causal Set Poset (Cap 112)", icon: GitCommitHorizontal },
  { id: "schwinger-vacuum", label: "Schwinger Vacuum Harvester (Option B)", icon: Zap },
  { id: "m-theory-g2", label: "M-Theory G2 Compactifier (Cap 107)", icon: Atom },
  { id: "happy-holographic-qec", label: "HaPPY Holographic QEC (Cap 108)", icon: Network },
  { id: "ktheory-dbrane", label: "K-Theory D-Brane (Cap 109)", icon: Layers },
  { id: "kugelblitz-hawking", label: "Kugelblitz Hawking Gen (Option B)", icon: Flame },
  { id: "string-field-theory", label: "String Field Theory (Cap 104)", icon: GitPullRequest },
  { id: "mirror-symmetry", label: "Mirror Symmetry (Cap 105)", icon: FlipHorizontal },
  { id: "fibonacci-anyon", label: "Fibonacci Anyons (Cap 106)", icon: Network },
  { id: "monopole-battery", label: "Monopole Battery (Option B)", icon: BatteryCharging },
  { id: "teleparallel-gravity", label: "Teleparallel Gravity (Cap 101)", icon: Compass },
  { id: "spin-foam", label: "Spin-Foam Quantizer (Cap 102)", icon: Box },
  { id: "noncommutative-spacetime", label: "Non-Commutative Spacetime (Cap 103)", icon: Maximize2 },
  { id: "antimatter-fusion", label: "Antimatter Fusion Rocket (Option B)", icon: Rocket },
  { id: "centesimal-quantum-gravity", label: "Centesimal Quantum Gravity (Century Cap 100)", icon: Award },
  { id: "asymptotic-safety", label: "Asymptotic Safety RG", icon: TrendingDown },
  { id: "horava-lifshitz", label: "Horava-Lifshitz Scaling", icon: Compass },
  { id: "magneto-inertial-fusion", label: "Magneto-Inertial Fusion", icon: Flame },
  { id: "ryu-takayanagi", label: "Ryu-Takayanagi Siphon", icon: Globe },
  { id: "dbrane-tadpole", label: "D-Brane Tadpole", icon: Filter },
  { id: "novikov-geodesic", label: "Novikov Geodesic", icon: RotateCcw },
  { id: "mhd-plasma-stealth", label: "MHD Plasma Stealth", icon: Wind },
  { id: "inflaton-reheating", label: "Inflaton Reheating", icon: Flame },
  { id: "randall-sundrum", label: "Randall-Sundrum 5D", icon: Layers },
  { id: "cosmic-censorship", label: "Cosmic Censorship", icon: ShieldAlert },
  { id: "deep-crustal-mhd", label: "Deep-Crustal MHD", icon: Mountain },
  { id: "everett-branch", label: "Everett Multiverse", icon: GitBranch },
  { id: "er-bridge", label: "ER=EPR Bridge Siphon", icon: Atom },
  { id: "false-vacuum", label: "False Vacuum Shield", icon: ShieldAlert },
  { id: "orbital-hpm", label: "Orbital HPM Grid", icon: Radio },
  { id: "desitter-repulsion", label: "de Sitter Repulsion", icon: Globe },
  { id: "calabi-yau", label: "Calabi-Yau 10D", icon: Layers },
  { id: "cauchy-chronology", label: "Cauchy Chronology", icon: Clock },
  { id: "hyperspectral-interceptor", label: "Hyperspectral Swarm", icon: Satellite },
  { id: "dark-energy", label: "Dark Energy Harvester", icon: Sparkles },
  { id: "casimir-vacuum", label: "Casimir Vacuum", icon: Zap },
  { id: "anyon-braiding", label: "Anyon Braiding Matrix", icon: Binary },
  { id: "qkd-space-mesh", label: "Interstellar QKD Mesh", icon: Network },
  { id: "quantum-gravitational", label: "Quantum Gravitational", icon: Radio },
  { id: "tachyon-horizon", label: "Tachyon Horizon", icon: Clock },
  { id: "singularity-containment", label: "Singularity Containment", icon: Flame },
  { id: "cluster-federation", label: "Cluster Federation", icon: Globe2 },
  { id: "solar-sail-laser", label: "Solar Sail Laser", icon: Sun },
  { id: "magnetosphere-dynamo", label: "Magnetosphere Dynamo", icon: Globe },
  { id: "mantle-geoneutrino", label: "Mantle Geoneutrino", icon: Flame },
  { id: "cislunar-relay", label: "Cis-Lunar Relay", icon: Satellite },
  { id: "muon-tomography", label: "Muon Tomography", icon: Mountain },
  { id: "antimatter-containment", label: "Antimatter Containment", icon: Flame },
  { id: "redteam-cluster", label: "Red-Team Cluster", icon: Skull },
  { id: "gravitational-seismic", label: "Gravitational Seismic", icon: Activity },
  { id: "counter-quantum", label: "Counter-Quantum", icon: Lock },
  { id: "plasma-shield", label: "Plasma Shield", icon: Sun },
  { id: "neutrino-array", label: "Neutrino Array", icon: Atom },
  { id: "cognitive-ew", label: "Cognitive EW", icon: Radio },
  { id: "atomic-clock", label: "Atomic Clock", icon: Clock },
  { id: "marine-sonar", label: "Ocean Sonar", icon: Waves },
  { id: "orbital-debris", label: "Debris Deflector", icon: Orbit },
  { id: "airgap-exploit-swarm", label: "Zero-Day Swarm", icon: Binary },
  { id: "photonic-quantum", label: "Photonic Quantum", icon: Sparkles },
  { id: "geomagnetic-shield", label: "CME Solar Shield", icon: Sun },
  { id: "haps-stratosphere", label: "HAPS Swarm", icon: Plane },
  { id: "neuromorphic-snn", label: "Neuro SNN", icon: Cpu },
  { id: "deep-space-laser", label: "Deep-Space Laser", icon: Satellite },
  { id: "hypersonic-defense", label: "Hypersonic Defense", icon: Rocket },
  { id: "ai-depoison", label: "AI De-Poison", icon: Scissors },
  { id: "space-ground-qkd", label: "Space QKD", icon: Atom },
  { id: "drone-swarm-shield", label: "Drone Shield", icon: Crosshair },
  { id: "subsea-cable", label: "Subsea Fiber", icon: Waves },
  { id: "neural-bci", label: "Neural BCI", icon: Brain },
  { id: "intergrid-failover", label: "Inter-Grid", icon: Zap },
  { id: "telecom-5g", label: "5G/6G RAN", icon: Antenna },
  { id: "orbital-laser", label: "Orbital Laser", icon: Globe2 },
  { id: "ai-immune", label: "AI Immune", icon: Dna },
  { id: "firmware-attestation", label: "Firmware UEFI", icon: Cpu },
  { id: "industrial-scada", label: "SCADA Kinetic", icon: Zap },
  { id: "regulatory-commander", label: "SEC 8-K Legal", icon: Scale },
  { id: "micro-hotpatch", label: "Micro-Hotpatch", icon: Cpu },
  { id: "cas-redteam", label: "CAS Red-Team", icon: Flame },
  { id: "apt-attribution", label: "APT Attribution", icon: Globe2 },
  { id: "cloud-forensics", label: "Forensic Vault", icon: HardDrive },
  { id: "crossplane-mesh", label: "Cross-Plane Mesh", icon: Network },
  { id: "kyber-mesh-vpn", label: "Kyber PQC Mesh", icon: Radio },
  { id: "labyrinth-honeynet", label: "Honeynet Labyrinth", icon: Compass },
  { id: "airgap-llm-guard", label: "Air-Gapped LLM", icon: Cpu },
  { id: "deobfuscator", label: "De-Obfuscator", icon: Code2 },
  { id: "workload-identity", label: "Workload SPIFFE", icon: Fingerprint },
  { id: "hunting-swarm", label: "Hunter Swarm", icon: Bot },
  { id: "canary-fabric", label: "Canary Fabric", icon: Radio },
  { id: "hardware-enclave", label: "Hardware Enclave", icon: Cpu },
  { id: "web3-security", label: "Web3 Security", icon: Coins },
  { id: "sdn-shield", label: "SDN Micro-Shield", icon: Zap },
  { id: "darkweb-radar", label: "Dark Web Radar", icon: Skull },
  { id: "zkp-compliance", label: "ZKP Attestation", icon: FileCheck2 },
  { id: "d3fend-matrix", label: "MITRE D3FEND", icon: Grid3X3 },
  { id: "ai-spm", label: "AI-SPM & LLMs", icon: Bot },
  { id: "kms-hsm", label: "KMS HSM & Shamir", icon: KeyRound },
  { id: "bloodhound", label: "Active Directory", icon: Network },
  { id: "forensics", label: "Live Forensics", icon: Microscope },
  { id: "api-shield", label: "API Shield (BOLA)", icon: ShieldAlert },
  { id: "adversary-emulation", label: "Adversary Emulation", icon: Crosshair },
  { id: "iac-drift", label: "IaC Drift Engine", icon: GitPullRequest },
  { id: "sbom-vex", label: "SBOM & OpenVEX", icon: PackageCheck },
  { id: "itdr", label: "Identity (ITDR)", icon: Fingerprint },
  { id: "cart-paths", label: "Attack Paths (CART)", icon: GitBranch },
  { id: "ai-soc", label: "AI SOC Triage", icon: ShieldAlert },
  { id: "threat-hunting", label: "Threat Hunting", icon: Search },
  { id: "anti-ransomware", label: "Anti-Ransomware", icon: AlertOctagon },
  { id: "dspm", label: "Cloud DSPM", icon: Database },
  { id: "cti-hub", label: "CTI & STIX", icon: Share2 },
  { id: "enterprise", label: "Enterprise Hub", icon: ShieldCheck },
  { id: "enclave", label: "Zero Egress Enclave", icon: Lock },
  { id: "threat-modeling", label: "Threat Modeling", icon: FileCheck },
  { id: "quantum-safe", label: "Quantum Safe PQC", icon: Cpu },
  { id: "ebpf-telemetry", label: "eBPF SIEM", icon: Terminal },
  { id: "cspm", label: "Cloud Posture", icon: Cloud },
  { id: "supply-chain", label: "Supply Chain", icon: Package },
  { id: "ztna", label: "Zero-Trust", icon: Network },
  { id: "adversary-matrix", label: "MITRE ATT&CK", icon: Swords },
  { id: "easm", label: "Shadow IT", icon: Globe },
  { id: "consensus", label: "Multi-AI Debate", icon: Swords },
  { id: "deep-analysis", label: "Deep Attacks", icon: Flame },
  { id: "detonation", label: "Malware Lab", icon: Biohazard },
  { id: "rules", label: "Rule Forge", icon: ScrollText },
  { id: "deception", label: "Honeypots", icon: Radio },
  { id: "defense-grid", label: "Defense Grid", icon: Network },
  { id: "cyber-range", label: "Cyber Range", icon: Crosshair },
  { id: "incidents", label: "Incidents & SOAR", icon: AlertTriangle },
  { id: "observability", label: "Observability", icon: Activity },
  { id: "posture", label: "Security Shield", icon: Shield },
  { id: "copilot", label: "AI Copilot", icon: Sparkles },
  { id: "intel", label: "Intel Hub", icon: Radar },
  { id: "redteam", label: "Red Team", icon: ShieldAlert },
  { id: "schedules", label: "Schedules", icon: Clock },
  { id: "asm", label: "ASM", icon: Activity },
  { id: "autofix", label: "Auto-Fix", icon: GitBranch },
  { id: "compliance", label: "Compliance", icon: FileCheck },
  { id: "health", label: "Health", icon: HeartPulse },
  { id: "threats", label: "Threats", icon: Rss },
  { id: "warroom", label: "War Room", icon: Globe },
] as const;

type TabId = (typeof tabs)[number]["id"];

const CORE_TAB_IDS = new Set([
  "overview",
  "incidents",
  "observability",
  "posture",
  "copilot",
  "intel",
  "redteam",
  "schedules",
  "asm",
  "autofix",
  "compliance",
  "health",
  "threats",
  "warroom",
  "ai-soc",
  "threat-hunting",
  "defense-grid",
  "cyber-range",
]);

const CLOUD_TAB_IDS = new Set([
  "cspm",
  "supply-chain",
  "ztna",
  "easm",
  "dspm",
  "cti-hub",
  "enterprise",
  "enclave",
  "threat-modeling",
  "quantum-safe",
  "ebpf-telemetry",
  "kms-hsm",
  "bloodhound",
  "api-shield",
  "iac-drift",
  "sbom-vex",
  "itdr",
  "cart-paths",
  "ai-spm",
  "crossplane-mesh",
  "workload-identity",
  "hardware-enclave",
  "web3-security",
  "sdn-shield",
  "zkp-compliance",
  "d3fend-matrix",
  "cloud-forensics",
  "regulatory-commander",
  "anti-ransomware",
  "enterprise-platform-suite",
  "ebpf-soc2-studio",
  "board-dossier",
  "soc-playbooks",
  "war-drill-arena",
  "revops-pipeline",
  "series-a-scale",
  "global-scale-syndicate",
  "multicloud-cluster-ops",
]);

const OFFENSIVE_TAB_IDS = new Set([
  "adversary-matrix",
  "adversary-emulation",
  "forensics",
  "consensus",
  "deep-analysis",
  "detonation",
  "rules",
  "deception",
  "labyrinth-honeynet",
  "canary-fabric",
  "hunting-swarm",
  "deobfuscator",
  "micro-hotpatch",
  "cas-redteam",
  "apt-attribution",
  "darkweb-radar",
  "redteam-cluster",
  "airgap-exploit-swarm",
]);

const ENABLE_LABS = process.env.NEXT_PUBLIC_ENABLE_LABS === "true";

export default function DashboardPage() {
  const [activeTab, setActiveTab] = useState<TabId>("overview");
  const [selectedCategory, setSelectedCategory] = useState<"all" | "core" | "cloud" | "offensive" | "frontier">(
    ENABLE_LABS ? "all" : "core"
  );
  const [searchQuery, setSearchQuery] = useState("");

  const visibleTabs = ENABLE_LABS
    ? tabs
    : tabs.filter(
        (t) => CORE_TAB_IDS.has(t.id) || CLOUD_TAB_IDS.has(t.id) || OFFENSIVE_TAB_IDS.has(t.id)
      );

  useEffect(() => {
    if (typeof window === "undefined") return;
    const requestedTab = new URLSearchParams(window.location.search).get("tab");
    if (requestedTab && visibleTabs.some((t) => t.id === requestedTab)) {
      setActiveTab(requestedTab as TabId);
    }
    // Sync initial URL query param once on mount
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const filteredTabs = visibleTabs.filter((tab) => {
    if (searchQuery.trim()) {
      const q = searchQuery.toLowerCase();
      return tab.label.toLowerCase().includes(q) || tab.id.toLowerCase().includes(q);
    }

    if (selectedCategory === "core" && !CORE_TAB_IDS.has(tab.id)) return false;
    if (selectedCategory === "cloud" && !CLOUD_TAB_IDS.has(tab.id)) return false;
    if (selectedCategory === "offensive" && !OFFENSIVE_TAB_IDS.has(tab.id)) return false;
    if (
      selectedCategory === "frontier" &&
      (CORE_TAB_IDS.has(tab.id) || CLOUD_TAB_IDS.has(tab.id) || OFFENSIVE_TAB_IDS.has(tab.id))
    )
      return false;

    return true;
  });

  return (
    <main className="min-h-screen bg-black text-emerald-50 font-sans selection:bg-emerald-500/30">
      <div className="absolute inset-0 bg-[radial-gradient(ellipse_at_top,_var(--tw-gradient-stops))] from-emerald-900/10 via-black to-black z-0 pointer-events-none" />

      <div className="relative z-10 max-w-6xl mx-auto px-4 py-8">
        {/* Header */}
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 mb-8">
          <div className="flex items-center gap-3">
            <div className="p-2 bg-emerald-900/30 rounded-lg">
              <Shield className="w-6 h-6 text-emerald-400" />
            </div>
            <div>
              <div className="flex items-center gap-2.5 flex-wrap">
                <h1 className="text-2xl font-black tracking-tight text-white">Command Center</h1>
                <span className="px-2 py-0.5 rounded-full text-[10px] font-mono font-bold bg-emerald-500/15 text-emerald-300 border border-emerald-500/30">
                  {ENABLE_LABS
                    ? `v${PLATFORM_VERSION} • ${PLATFORM_WAVES_RANGE} • ${PLATFORM_CAPABILITIES_COUNT} Labs Enabled`
                    : `v${PLATFORM_VERSION} • Supported Core Workflow`}
                </span>
              </div>
              <p className="text-xs text-zinc-500 font-mono">
                {ENABLE_LABS
                  ? `SageAI Experimental Grid • ${visibleTabs.length} Mounted Modules`
                  : `SageAI Defensive Scanner • ${visibleTabs.length} Core & Cloud Modules (Experimental Labs Disabled)`}
              </p>
            </div>
          </div>

          {/* Quick Search */}
          <div className="relative w-full sm:w-72">
            <Search className="w-4 h-4 text-zinc-400 absolute left-3 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              placeholder={`Search ${visibleTabs.length} modules...`}
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              className="w-full bg-zinc-900/80 border border-zinc-800 rounded-lg pl-9 pr-8 py-2 text-xs text-white placeholder-zinc-500 focus:outline-none focus:border-emerald-500 transition-colors font-mono"
            />
            {searchQuery && (
              <button
                type="button"
                onClick={() => setSearchQuery("")}
                className="absolute right-2.5 top-1/2 -translate-y-1/2 text-zinc-400 hover:text-white"
                title="Clear search"
              >
                <X className="w-3.5 h-3.5" />
              </button>
            )}
          </div>
        </div>

        {/* Category Filter Pills */}
        <div className="flex items-center gap-2 overflow-x-auto pb-2 mb-4 text-xs scrollbar-none">
          {(
            [
              { id: "core", label: "Core SOC & Ops", count: visibleTabs.filter((t) => CORE_TAB_IDS.has(t.id)).length },
              { id: "cloud", label: "Cloud & Identity", count: visibleTabs.filter((t) => CLOUD_TAB_IDS.has(t.id)).length },
              { id: "offensive", label: "Offensive & Deception", count: visibleTabs.filter((t) => OFFENSIVE_TAB_IDS.has(t.id)).length },
              ...(ENABLE_LABS
                ? [
                    {
                      id: "frontier" as const,
                      label: "Frontier Systems",
                      count: visibleTabs.filter(
                        (t) => !CORE_TAB_IDS.has(t.id) && !CLOUD_TAB_IDS.has(t.id) && !OFFENSIVE_TAB_IDS.has(t.id)
                      ).length,
                    },
                    { id: "all" as const, label: "All Modules", count: visibleTabs.length },
                  ]
                : [{ id: "all" as const, label: "All Modules", count: visibleTabs.length }]),
            ] as const
          ).map((cat) => {
            const isSelected = selectedCategory === cat.id;
            return (
              <button
                type="button"
                key={cat.id}
                onClick={() => setSelectedCategory(cat.id)}
                className={`px-3 py-1.5 rounded-full font-medium transition-all whitespace-nowrap flex items-center gap-1.5 ${
                  isSelected
                    ? "bg-emerald-500/20 text-emerald-300 border border-emerald-500/60 shadow-sm shadow-emerald-950"
                    : "bg-zinc-900/60 text-zinc-400 hover:text-zinc-200 border border-zinc-800 hover:bg-zinc-900"
                }`}
              >
                <span>{cat.label}</span>
                <span className="text-[10px] px-1.5 py-0.2 rounded-full bg-zinc-800/80 text-zinc-400 font-mono">
                  {cat.count}
                </span>
              </button>
            );
          })}
        </div>

        {/* Tab Navigation */}
        <div className="flex gap-1 mb-8 overflow-x-auto pb-1 border-b border-zinc-800">
          {filteredTabs.map((tab) => {
            const isActive = activeTab === tab.id;
            return (
              <button
                type="button"
                key={tab.id}
                onClick={() => setActiveTab(tab.id)}
                className={`flex items-center gap-2 px-3.5 py-2 rounded-t-lg text-xs font-bold transition-all whitespace-nowrap ${
                  isActive
                    ? "bg-emerald-900/30 text-emerald-400 border-b-2 border-emerald-500"
                    : "text-zinc-500 hover:text-zinc-300 hover:bg-zinc-900/40"
                }`}
              >
                <tab.icon className="w-3.5 h-3.5" />
                {tab.label}
              </button>
            );
          })}
          {filteredTabs.length === 0 && (
            <div className="py-2.5 px-3 text-xs text-zinc-500 italic flex items-center gap-2">
              No modules match &quot;{searchQuery}&quot;.
              <button
                type="button"
                onClick={() => {
                  setSearchQuery("");
                  setSelectedCategory("all");
                }}
                className="text-emerald-400 underline font-mono ml-2 hover:text-emerald-300 not-italic"
              >
                Reset search filter
              </button>
            </div>
          )}
        </div>

        {/* Tab Content */}
        <div className="min-h-[500px]">
          {activeTab === "overview" && <DashboardOverview />}
          {activeTab === "global-scale-syndicate" && <GlobalScaleSyndicateStudio />}
          {activeTab === "series-a-scale" && <SeriesAScaleStudio />}
          {activeTab === "enterprise-platform-suite" && <EnterprisePlatformSuiteStudio />}
          {activeTab === "ebpf-soc2-studio" && <EbpfPolicyAndSoc2Studio />}
          {activeTab === "board-dossier" && <BoardDossierStudio />}
          {activeTab === "soc-playbooks" && <SocPlaybookStudio />}
          {activeTab === "war-drill-arena" && <RedBlueWarDrillStudio />}
          {activeTab === "multicloud-cluster-ops" && <MultiCloudClusterStudio />}
          {activeTab === "kashiwara-schapira-microlocal" && <KashiwaraMicrolocalStudio />}
          {activeTab === "macdonald-daha-polynomial" && <MacdonaldDAHAStudio />}
          {activeTab === "gromov-eliashberg-symplectic" && <GromovSymplecticStudio />}
          {activeTab === "planetary-f-layer-slurry-supergrid" && <FLayerSlurryStudio />}
          {activeTab === "faltings-almost-etale" && <FaltingsAlmostEtaleStudio />}
          {activeTab === "beilinson-bernstein-localization" && <BeilinsonBernsteinStudio />}
          {activeTab === "connes-kreimer-hopf" && <ConnesKreimerStudio />}
          {activeTab === "planetary-outer-core-tangent-cylinder-jet" && <TangentCylinderJetStudio />}
          {activeTab === "scholze-perfectoid-spaces" && <ScholzePerfectoidStudio />}
          {activeTab === "borcherds-kac-moody-moonshine" && <BorcherdsMonsterMoonshineStudio />}
          {activeTab === "kontsevich-noncommutative-motives" && <KontsevichMotivesStudio />}
          {activeTab === "planetary-innermost-inner-core-anisotropy" && <InnermostInnerCoreStudio />}
          {activeTab === "fargues-fontaine-curve" && <FarguesFontaineStudio />}
          {activeTab === "voevodsky-bloch-kato" && <VoevodskyBlochKatoStudio />}
          {activeTab === "donaldson-gauge-moduli" && <DonaldsonGaugeStudio />}
          {activeTab === "planetary-coupled-dynasphere-resonance" && <CoupledDynasphereStudio />}
          {activeTab === "gaitsgory-categorical-langlands" && <GaitsgoryLanglandsStudio />}
          {activeTab === "wiles-taylor-modularity-lifting" && <WilesModularityStudio />}
          {activeTab === "atiyah-singer-index-heat-kernel" && <AtiyahSingerIndexStudio />}
          {activeTab === "planetary-geomagnetic-reversal-flux-capacitor" && <GeomagneticFluxCapacitorStudio />}
          {activeTab === "hirzebruch-riemann-roch" && <HirzebruchToddStudio />}
          {activeTab === "weil-conjectures-purity" && <WeilFrobeniusPurityStudio />}
          {activeTab === "kontsevich-cyclic-homotopy" && <CyclicHomotopyStudio />}
          {activeTab === "planetary-birkeland-auroral-electrojet" && <BirkelandElectrojetStudio />}
          {activeTab === "grothendieck-standard-conjectures" && <GrothendieckConjecturesStudio />}
          {activeTab === "hodge-deligne-mixed-motives" && <HodgeDeligneStudio />}
          {activeTab === "serre-tate-canonical-lift" && <SerreTateLiftStudio />}
          {activeTab === "planetary-telluric-schumann-cavity" && <SchumannCavityStudio />}
          {activeTab === "tate-shafarevich-selmer" && <TateShafarevichStudio />}
          {activeTab === "bloch-kato-tamagawa" && <BlochKatoTamagawaStudio />}
          {activeTab === "fontaine-mazur-geometricity" && <FontaineMazurStudio />}
          {activeTab === "planetary-piezoelectric-tectonic-subduction" && <PiezoSubductionStudio />}
          {activeTab === "ihara-galois-braid" && <IharaGaloisBraidStudio />}
          {activeTab === "shimura-taniyama-modular" && <ShimuraTaniyamaStudio />}
          {activeTab === "stark-regulator-values" && <StarkRegulatorStudio />}
          {activeTab === "planetary-oceanic-thermohaline" && <ThermohalineSupergridStudio />}
          {activeTab === "mazur-eisenstein-torsion" && <MazurEisensteinStudio />}
          {activeTab === "ribet-level-lowering" && <RibetLevelLoweringStudio />}
          {activeTab === "iwasawa-main-conjecture" && <IwasawaMainConjectureStudio />}
          {activeTab === "planetary-stratospheric-jetstream" && <StratosphericJetstreamStudio />}
          {activeTab === "kato-euler-system" && <KatoEulerSystemStudio />}
          {activeTab === "gross-zagier-heegner" && <GrossZagierHeegnerStudio />}
          {activeTab === "faltings-mordell-finiteness" && <FaltingsMordellStudio />}
          {activeTab === "planetary-mesospheric-plasma" && <MesosphericPlasmaStudio />}
          {activeTab === "szpiro-abc-height" && <SzpiroAbcHeightStudio />}
          {activeTab === "andre-oort-shimura" && <AndreOortShimuraStudio />}
          {activeTab === "langlands-arthur-trace" && <ArthurEndoscopyStudio />}
          {activeTab === "planetary-thermospheric-dynamo" && <ThermosphericDynamoStudio />}
          {activeTab === "jacquet-langlands-quaternion" && <JacquetLanglandsStudio />}
          {activeTab === "beilinson-deligne-regulator" && <BeilinsonRegulatorStudio />}
          {activeTab === "milnor-norm-residue" && <MilnorKTheoryStudio />}
          {activeTab === "planetary-exospheric-geocorona" && <ExosphericGeocoronaStudio />}
          {activeTab === "kollar-birkar-mmp" && <KollarBirkarStudio />}
          {activeTab === "perelman-w-entropy" && <PerelmanWEntropyStudio />}
          {activeTab === "kontsevich-wall-crossing" && <KontsevichWallStudio />}
          {activeTab === "planetary-van-allen-belt" && <VanAllenBeltStudio />}
          {activeTab === "nakajima-quiver-yangian" && <NakajimaQuiverStudio />}
          {activeTab === "pandharipande-thomas-bps" && <PandharipandeThomasStudio />}
          {activeTab === "joyce-song-hall" && <JoyceSongHallStudio />}
          {activeTab === "planetary-ring-current" && <RingCurrentAlfvenStudio />}
          {activeTab === "maulik-okounkov-qc" && <MaulikOkounkovStudio />}
          {activeTab === "bridgeland-stability" && <BridgelandStabilityStudio />}
          {activeTab === "getzler-kapranov-operad" && <GetzlerKapranovStudio />}
          {activeTab === "planetary-magnetotail" && <MagnetotailPlasmoidStudio />}
          {activeTab === "costello-bv-renorm" && <CostelloBvRenormStudio />}
          {activeTab === "ptvv-shifted-symplectic" && <ShiftedSymplecticStudio />}
          {activeTab === "gaitsgory-rozenblyum-dag" && <GaitsgoryRozenblyumStudio />}
          {activeTab === "planetary-magnetopause" && <MagnetopauseVortexStudio />}
          {activeTab === "kapustin-witten-sduality" && <KapustinWittenStudio />}
          {activeTab === "ben-zvi-nadler-betti" && <BenZviNadlerStudio />}
          {activeTab === "khovanov-barnatan-tangle" && <KhovanovTangleStudio />}
          {activeTab === "planetary-polar-cusp" && <PolarCuspFunnelStudio />}
          {activeTab === "webster-klr-cat" && <WebsterKlrStudio />}
          {activeTab === "elias-williamson-soergel" && <SoergelBimoduleStudio />}
          {activeTab === "chuang-rouquier-sl2" && <ChuangRouquierStudio />}
          {activeTab === "planetary-akr-maser" && <AuroralAkrMaserStudio />}
          {activeTab === "lusztig-canonical-basis" && <LusztigCanonicalStudio />}
          {activeTab === "kashiwara-crystal-graph" && <KashiwaraCrystalStudio />}
          {activeTab === "fomin-zelevinsky-cluster" && <FominZelevinskyStudio />}
          {activeTab === "planetary-electrojet" && <AuroralElectrojetStudio />}
          {activeTab === "kac-moody-affine" && <KacMoodyAffineStudio />}
          {activeTab === "frenkel-voa-chiral" && <FrenkelVoaStudio />}
          {activeTab === "borcherds-moonshine" && <Wave77BorcherdsMoonshineStudio />}
          {activeTab === "planetary-plasmapause" && <PlasmapauseWhistlerStudio />}
          {activeTab === "chiral-de-rham" && <ChiralDeRhamStudio />}
          {activeTab === "bd-chiral-operad" && <BdChiralOperadStudio />}
          {activeTab === "planetary-polar-wind" && <PolarWindOutflowStudio />}
          {activeTab === "kapustin-orlov" && <KapustinOrlovBModelStudio />}
          {activeTab === "teleman-cohft" && <TelemanCohftStudio />}
          {activeTab === "givental-r-matrix" && <GiventalRMatrixStudio />}
          {activeTab === "planetary-iar" && <IonosphericAlfvenResonatorStudio />}
          {activeTab === "dubrovin-frobenius" && <DubrovinFrobeniusStudio />}
          {activeTab === "okounkov-pandharipande" && <OkounkovPandharipandeStudio />}
          {activeTab === "maulik-nekovar" && <MaulikNekovarStudio />}
          {activeTab === "planetary-telluric" && <TelluricCurrentSupergridStudio />}
          {activeTab === "kontsevich-manin" && <KontsevichManinGwStudio />}
          {activeTab === "behrend-fantechi" && <BehrendFantechiStudio />}
          {activeTab === "graber-pandharipande" && <GraberPandharipandeStudio />}
          {activeTab === "planetary-cmb-coupling" && <CmbCouplingSupergridStudio />}
          {activeTab === "fulton-pandharipande" && <FultonPandharipandeStudio />}
          {activeTab === "harris-morrison" && <HarrisMorrisonStudio />}
          {activeTab === "vakil-murphy" && <VakilMurphyStudio />}
          {activeTab === "planetary-inner-core-rot" && <InnerCoreSuperrotationStudio />}
          {activeTab === "kollar-mori" && <KollarMoriBirationalStudio />}
          {activeTab === "bchm-mmp" && <BchmFiniteGenStudio />}
          {activeTab === "kawamata-klt" && <KawamataKltStudio />}
          {activeTab === "planetary-litho-piezo" && <LithoPiezoSupergridStudio />}
          {activeTab === "mori-bend-break" && <MoriBendBreakStudio />}
          {activeTab === "campana-rc" && <CampanaRcStudio />}
          {activeTab === "debarre-fano" && <DebarreFanoStudio />}
          {activeTab === "planetary-abyssal-salinity" && <AbyssalSalinitySupergridStudio />}
          {activeTab === "iskovskikh-manin" && <IskovskikhManinQuarticStudio />}
          {activeTab === "pukhlikov-rigidity" && <PukhlikovRigidityStudio />}
          {activeTab === "cheltsov-alpha" && <CheltsovAlphaStudio />}
          {activeTab === "planetary-supercritical-brine" && <SupercriticalBrineStudio />}
          {activeTab === "fujita-odaka" && <FujitaOdakaDeltaStudio />}
          {activeTab === "blum-liu-xu" && <BlumLiuXuStudio />}
          {activeTab === "donaldson-futaki" && <DonaldsonFutakiStudio />}
          {activeTab === "planetary-jetstream-kite" && <JetstreamKiteSupergridStudio />}
          {activeTab === "chen-donaldson-sun" && <ChenDonaldsonSunStudio />}
          {activeTab === "tian-mabuchi" && <TianMabuchiStudio />}
          {activeTab === "bbj-variational" && <BbjVariationalStudio />}
          {activeTab === "planetary-noctilucent-ice" && <NoctilucentIceSupergridStudio />}
          {activeTab === "szekelyhidi-calabi" && <SzekelyhidiCalabiStudio />}
          {activeTab === "paul-tian-cm" && <PaulTianCmStudio />}
          {activeTab === "li-xu-volume" && <LiXuVolumeStudio />}
          {activeTab === "planetary-thermospheric-tidal" && <ThermosphericTidalStudio />}
          {activeTab === "hein-sun" && <HeinSunTangentStudio />}
          {activeTab === "liu-xu-cubic" && <LiuXuCubicStudio />}
          {activeTab === "abbasi-fano" && <AbbasiFanoStudio />}
          {activeTab === "planetary-lyman-alpha" && <LymanAlphaSupergridStudio />}
          {activeTab === "zhuang-destabilization" && <ZhuangDestabilizationStudio />}
          {activeTab === "xu-zhuang-fg" && <XuZhuangFgStudio />}
          {activeTab === "halpern-leistner" && <HalpernLeistnerStudio />}
          {activeTab === "planetary-plasmasheet" && <PlasmasheetReconnectionStudio />}
          {activeTab === "birkar-bab" && <BirkarBabStudio />}
          {activeTab === "hmx-acc" && <HmxAccStudio />}
          {activeTab === "bchm-mmp" && <BchmMmpStudio />}
          {activeTab === "planetary-magnetosheath" && <MagnetosheathCascadeStudio />}
          {activeTab === "shokurov-rc" && <ShokurovRcStudio />}
          {activeTab === "siu-plurigenera" && <SiuPlurigeneraStudio />}
          {activeTab === "kawamata-bpf" && <KawamataBpfStudio />}
          {activeTab === "planetary-bowshock" && <BowShockFermiStudio />}
          {activeTab === "mori-bend" && <MoriBendStudio />}
          {activeTab === "reid-pagoda" && <ReidPagodaStudio />}
          {activeTab === "corti-rigidity" && <CortiRigidityStudio />}
          {activeTab === "planetary-foreshock" && <ForeshockWhistlerStudio />}
          {activeTab === "sarkisov-link" && <SarkisovLinkStudio />}
          {activeTab === "iskovskikh-manin" && <IskovskikhManinQuarticStudio />}
          {activeTab === "clemens-griffiths" && <ClemensGriffithsStudio />}
          {activeTab === "planetary-icme" && <SolarWindIcmeStudio />}
          {activeTab === "artin-mumford" && <ArtinMumfordStudio />}
          {activeTab === "voisin-ch0" && <VoisinCh0Studio />}
          {activeTab === "ct-pirutka" && <CtPirutkaStudio />}
          {activeTab === "planetary-heliopause" && <HeliopausePickupStudio />}
          {activeTab === "schreieder-torsion" && <SchreiederTorsionStudio />}
          {activeTab === "kt-specialization" && <KtSpecializationStudio />}
          {activeTab === "nicaise-shinder" && <NicaiseShinderStudio />}
          {activeTab === "planetary-bowwave" && <InterstellarBowWaveStudio />}
          {activeTab === "kuznetsov-hpd" && <KuznetsovHpdStudio />}
          {activeTab === "addington-thomas" && <AddingtonThomasStudio />}
          {activeTab === "hassett-nl" && <HassettNlStudio />}
          {activeTab === "planetary-heliotail" && <HeliotailLymanStudio />}
          {activeTab === "bayer-macri" && <BayerMacriStudio />}
          {activeTab === "ppz-k3" && <PpzK3Studio />}
          {activeTab === "debarre-gm" && <DebarreGmStudio />}
          {activeTab === "planetary-dust-lorentz" && <InterstellarDustLorentzStudio />}
          {activeTab === "ogrady-hk" && <OgradyHkStudio />}
          {activeTab === "bbf-form" && <BbfFormStudio />}
          {activeTab === "markman-torelli" && <MarkmanTorelliStudio />}
          {activeTab === "planetary-cosmic-ray" && <CosmicRayModulationStudio />}
          {activeTab === "verbitsky-torelli" && <VerbitskyTorelliStudio />}
          {activeTab === "huybrechts-mukai" && <HuybrechtsMukaiStudio />}
          {activeTab === "yau-calabi" && <YauCalabiStudio />}
          {activeTab === "planetary-oort-lens" && <OortCloudLensingStudio />}
          {activeTab === "lurie-higher-topos-spectral" && <LurieToposStudio />}
          {activeTab === "grr-baum-fulton-macpherson" && <GRRBaumFultonStudio />}
          {activeTab === "kazhdan-lusztig-hecke" && <KazhdanLusztigStudio />}
          {activeTab === "icb-dendritic-solidification-supergrid" && <ICBSolidificationStudio />}
          {activeTab === "simpson-nonabelian-hodge" && <SimpsonHodgeStudio />}
          {activeTab === "cannon-thurston-hyperbolic" && <CannonThurstonStudio />}
          {activeTab === "waldhausen-algebraic-k" && <WaldhausenKTheoryStudio />}
          {activeTab === "ulvz-magneto-thermal-waveguide-supergrid" && <ULVZWaveguideStudio />}
          {activeTab === "yau-tian-donaldson-k-stability" && <YauTianDonaldsonStudio />}
          {activeTab === "deligne-lusztig-character" && <DeligneLusztigStudio />}
          {activeTab === "atiyah-segal-tqft" && <AtiyahSegalTQFTStudio />}
          {activeTab === "mantle-transition-zone-wadsleyite-supergrid" && <MantleWadsleyiteStudio />}
          {activeTab === "uhlenbeck-gauge-compactness" && <UhlenbeckCompactnessStudio />}
          {activeTab === "taubes-vortex-sw" && <TaubesVortexStudio />}
          {activeTab === "grothendieck-teichmuller-galois" && <GrothendieckTeichmullerStudio />}
          {activeTab === "geodynamo-helical-turbulent-supergrid" && <GeodynamoTurbulentStudio />}
          {activeTab === "perelman-ricci-flow" && <PerelmanRicciFlowStudio />}
          {activeTab === "gromov-witten-cohomology" && <GromovWittenStudio />}
          {activeTab === "quillen-determinant" && <QuillenDeterminantStudio />}
          {activeTab === "core-mantle-seebeck-supergrid" && <CoreMantleSeebeckStudio />}
          {activeTab === "kontsevich-deformation" && <KontsevichDeformationStudio />}
          {activeTab === "novikov-shubin" && <NovikovShubinStudio />}
          {activeTab === "aps-eta-firewall" && <ApsEtaFirewallStudio />}
          {activeTab === "magneto-acoustic-soliton-supergrid" && <MagnetoAcousticSolitonStudio />}
          {activeTab === "langlands-automorphic" && <LanglandsAutomorphicStudio />}
          {activeTab === "calabi-yau-mirror" && <CalabiYauMirrorStudio />}
          {activeTab === "connes-spectral-geometry" && <ConnesSpectralStudio />}
          {activeTab === "gravitational-phonon-lattice" && <GravitationalPhononStudio />}
          {activeTab === "spin7-cayley-shield" && <Spin7CayleyStudio />}
          {activeTab === "voevodsky-motivic-shield" && <VoevodskyMotivicStudio />}
          {activeTab === "twisted-k-theory" && <TwistedKTheoryStudio />}
          {activeTab === "rydberg-polariton-supergrid" && <RydbergPolaritonSupergridStudio />}
          {activeTab === "g2-octonionic-shield" && <G2OctonionicStudio />}
          {activeTab === "azumaya-brauer-shield" && <AzumayaBrauerStudio />}
          {activeTab === "cardy-boundary-cft" && <CardyBoundaryCftStudio />}
          {activeTab === "hydride-megabar-supergrid" && <HydrideMegabarSupergridStudio />}
          {activeTab === "fibonacci-anyon-braiding" && <FibonacciAnyonBraidingStudio />}
          {activeTab === "bgg-category-o-shield" && <BggCategoryOStudio />}
          {activeTab === "cryogenic-flux-qubit" && <CryogenicFluxQubitStudio />}
          {activeTab === "majorana-supergrid-power" && <MajoranaZeroModePowerStudio />}
          {activeTab === "revops-pipeline" && <RevOpsPipelineStudio />}
          {activeTab === "seiberg-witten-monopole" && <SeibergWittenStudio />}
          {activeTab === "heegaard-floer-bordered" && <HeegaardFloerStudio />}
          {activeTab === "geometric-satake-affine" && <GeometricSatakeAffineStudio />}
          {activeTab === "room-temp-diamagnetic-supergrid" && <DiamagneticSupergridPowerStudio />}
          {activeTab === "donaldson-thomas-sheaf" && <DonaldsonThomasStudio />}
          {activeTab === "floer-novikov-gradient" && <FloerNovikovStudio />}
          {activeTab === "beilinson-drinfeld-chiral" && <BeilinsonDrinfeldStudio />}
          {activeTab === "majorana-zero-supergrid" && <MajoranaSupergridPowerStudio />}
          {activeTab === "khovanov-foam-cobordism" && <KhovanovFoamStudio />}
          {activeTab === "derived-spectral-scheme" && <SpectralSchemeStudio />}
          {activeTab === "quantum-gromov-witten" && <QuantumCohomologyStudio />}
          {activeTab === "weyl-chiral-supergrid" && <WeylSupergridPowerStudio />}
          {activeTab === "cluster-algebra-associahedron" && <ClusterAssociahedronStudio />}
          {activeTab === "kashiwara-quantum-affine-yangian" && <QuantumYangianStudio />}
          {activeTab === "infinity-topos-lurie-cobordism" && <InfinityCobordismStudio />}
          {activeTab === "altermagnetic-magnon-supergrid" && <AltermagneticSupergridPowerStudio />}
          {activeTab === "chromatic-homotopy-morava" && <ChromaticMoravaStudio />}
          {activeTab === "symplectic-fukaya-floer" && <FukayaFloerStudio />}
          {activeTab === "operadic-bv-bar-cobar" && <OperadicBarCobarStudio />}
          {activeTab === "kagome-chern-supergrid" && <KagomeSupergridPowerStudio />}
          {activeTab === "hitchin-moduli-hyperkahler" && <HitchinModuliStudio />}
          {activeTab === "geometric-satake-kashiwara" && <GeometricSatakeStudio />}
          {activeTab === "homotopy-type-univalence" && <HomotopyUnivalenceStudio />}
          {activeTab === "twisted-bilayer-supergrid" && <TwistedSupergridPowerStudio />}
          {activeTab === "factorization-homology-tft" && <FactorizationHomologyStudio />}
          {activeTab === "condensed-liquid-mathematics" && <CondensedLiquidMathStudio />}
          {activeTab === "derived-shifted-symplectic" && <DerivedShiftedSymplecticStudio />}
          {activeTab === "quantum-thermoelectric-power" && <QuantumThermoelectricPowerStudio />}
          {activeTab === "topos-grothendieck-firewall" && <ToposGrothendieckStudio />}
          {activeTab === "motivic-galois-cohomology" && <MotivicGaloisStudio />}
          {activeTab === "resurgence-transseries-shield" && <ResurgenceTransseriesStudio />}
          {activeTab === "berry-curvature-power" && <BerryCurvaturePowerStudio />}
          {activeTab === "subfactor-jones-planars" && <SubfactorJonesPlanarStudio />}
          {activeTab === "bv-brst-cohomology" && <BVBRSTCohomologyStudio />}
          {activeTab === "adic-p-adic-holography" && <PAdicHolographyStudio />}
          {activeTab === "spin-caloritronic-power" && <SpinCaloritronicPowerStudio />}
          {activeTab === "mera-tensor-renorm" && <MERATensorRenormStudio />}
          {activeTab === "algebraic-qft-haag" && <AlgebraicQFTHaagStudio />}
          {activeTab === "skyrmion-instanton-qcd" && <SkyrmionInstantonStudio />}
          {activeTab === "time-crystal-power" && <TimeCrystalPowerStudio />}
          {activeTab === "matrix-bfss-fuzzball" && <MatrixBFSSFuzzballStudio />}
          {activeTab === "cft-defect-bcft" && <CFTDefectBCFTStudio />}
          {activeTab === "entanglement-wedge-cross" && <EntanglementWedgeStudio />}
          {activeTab === "bloch-schwinger-power" && <BlochSchwingerStudio />}
          {activeTab === "jt-wormhole-matrix" && <JTWormholeStudio />}
          {activeTab === "ds-static-patch" && <DSStaticPatchStudio />}
          {activeTab === "higher-form-twogroup" && <HigherFormTwoGroupStudio />}
          {activeTab === "unruh-rindler-power" && <UnruhRindlerStudio />}
          {activeTab === "complexity-holography" && <ComplexityHolographyStudio />}
          {activeTab === "carrollian-holography" && <CarrollianHolographyStudio />}
          {activeTab === "modular-bootstrap" && <ModularBootstrapStudio />}
          {activeTab === "casimir-sagnac-power" && <CasimirSagnacStudio />}
          {activeTab === "swampland-wgc" && <SwamplandWGCStudio />}
          {activeTab === "syk-chaos-guard" && <SYKChaosStudio />}
          {activeTab === "tmf-cohomology" && <TMFCohomologyStudio />}
          {activeTab === "ergosphere-spin-power" && <ErgosphereSpinStudio />}
          {activeTab === "celestial-holography" && <CelestialHolographyStudio />}
          {activeTab === "non-invertible-symtft" && <NonInvertibleSymTFTStudio />}
          {activeTab === "conformal-bootstrap" && <ConformalBootstrapStudio />}
          {activeTab === "axion-haloscope-power" && <AxionHaloscopeStudio />}
          {activeTab === "chern-simons-tqft" && <ChernSimonsTQFTStudio />}
          {activeTab === "quantum-extremal-island" && <QuantumExtremalIslandStudio />}
          {activeTab === "geometric-langlands" && <GeometricLanglandsStudio />}
          {activeTab === "alcubierre-lentz-warp" && <AlcubierreLentzWarpStudio />}
          {activeTab === "amplituhedron-scattering" && <AmplituhedronScatteringStudio />}
          {activeTab === "twistor-holonomy" && <TwistorHolonomyStudio />}
          {activeTab === "causal-set-lattice" && <CausalSetLatticeStudio />}
          {activeTab === "schwinger-vacuum" && <SchwingerVacuumStudio />}
          {activeTab === "m-theory-g2" && <MTheoryG2Studio />}
          {activeTab === "happy-holographic-qec" && <HaPPYHolographicStudio />}
          {activeTab === "ktheory-dbrane" && <KTheoryDBraneStudio />}
          {activeTab === "kugelblitz-hawking" && <KugelblitzHawkingStudio />}
          {activeTab === "string-field-theory" && <StringFieldTheoryStudio />}
          {activeTab === "mirror-symmetry" && <MirrorSymmetryStudio />}
          {activeTab === "fibonacci-anyon" && <FibonacciAnyonStudio />}
          {activeTab === "monopole-battery" && <MonopoleBatteryStudio />}
          {activeTab === "teleparallel-gravity" && <TeleparallelGravityStudio />}
          {activeTab === "spin-foam" && <SpinFoamStudio />}
          {activeTab === "noncommutative-spacetime" && <NonCommutativeSpacetimeStudio />}
          {activeTab === "antimatter-fusion" && <AntimatterFusionStudio />}
          {activeTab === "centesimal-quantum-gravity" && <CentesimalQuantumGravityStudio />}
          {activeTab === "asymptotic-safety" && <AsymptoticSafetyStudio />}
          {activeTab === "horava-lifshitz" && <HoravaLifshitzStudio />}
          {activeTab === "magneto-inertial-fusion" && <MagnetoInertialFusionStudio />}
          {activeTab === "ryu-takayanagi" && <RyuTakayanagiStudio />}
          {activeTab === "dbrane-tadpole" && <DBraneTadpoleStudio />}
          {activeTab === "novikov-geodesic" && <NovikovGeodesicStudio />}
          {activeTab === "mhd-plasma-stealth" && <MHDPlasmaStealthStudio />}
          {activeTab === "inflaton-reheating" && <InflatonReheatingStudio />}
          {activeTab === "randall-sundrum" && <RandallSundrumStudio />}
          {activeTab === "cosmic-censorship" && <CosmicCensorshipStudio />}
          {activeTab === "deep-crustal-mhd" && <DeepCrustalMHDStudio />}
          {activeTab === "everett-branch" && <EverettBranchStudio />}
          {activeTab === "er-bridge" && <ERBridgeSiphonStudio />}
          {activeTab === "false-vacuum" && <FalseVacuumShieldStudio />}
          {activeTab === "orbital-hpm" && <OrbitalHPMStudio />}
          {activeTab === "desitter-repulsion" && <DeSitterRepulsionStudio />}
          {activeTab === "calabi-yau" && <CalabiYauModuliStudio />}
          {activeTab === "cauchy-chronology" && <CauchyChronologyStudio />}
          {activeTab === "hyperspectral-interceptor" && <HyperspectralInterceptorStudio />}
          {activeTab === "dark-energy" && <DarkEnergyStudio />}
          {activeTab === "casimir-vacuum" && <CasimirVacuumStudio />}
          {activeTab === "anyon-braiding" && <AnyonBraidingStudio />}
          {activeTab === "qkd-space-mesh" && <QKDSpaceMeshStudio />}
          {activeTab === "quantum-gravitational" && <QuantumGravitationalStudio />}
          {activeTab === "tachyon-horizon" && <TachyonHorizonStudio />}
          {activeTab === "singularity-containment" && <SingularityContainmentStudio />}
          {activeTab === "cluster-federation" && <ClusterFederationStudio />}
          {activeTab === "solar-sail-laser" && <SolarSailLaserStudio />}
          {activeTab === "magnetosphere-dynamo" && <MagnetosphereDynamoStudio />}
          {activeTab === "mantle-geoneutrino" && <MantleGeoneutrinoStudio />}
          {activeTab === "cislunar-relay" && <CisLunarRelayStudio />}
          {activeTab === "muon-tomography" && <MuonTomographyStudio />}
          {activeTab === "antimatter-containment" && <AntimatterContainmentStudio />}
          {activeTab === "redteam-cluster" && <RedTeamClusterStudio />}
          {activeTab === "gravitational-seismic" && <GravitationalSeismicStudio />}
          {activeTab === "counter-quantum" && <CounterQuantumStudio />}
          {activeTab === "plasma-shield" && <PlasmaShieldStudio />}
          {activeTab === "neutrino-array" && <NeutrinoArrayStudio />}
          {activeTab === "cognitive-ew" && <CognitiveEWStudio />}
          {activeTab === "atomic-clock" && <AtomicClockStudio />}
          {activeTab === "marine-sonar" && <MarineSonarStudio />}
          {activeTab === "orbital-debris" && <OrbitalDebrisStudio />}
          {activeTab === "airgap-exploit-swarm" && <AirgapExploitStudio />}
          {activeTab === "photonic-quantum" && <PhotonicQuantumStudio />}
          {activeTab === "geomagnetic-shield" && <GeomagneticShieldStudio />}
          {activeTab === "haps-stratosphere" && <HAPSStratosphereStudio />}
          {activeTab === "neuromorphic-snn" && <NeuromorphicSNNStudio />}
          {activeTab === "deep-space-laser" && <DeepSpaceLaserStudio />}
          {activeTab === "hypersonic-defense" && <HypersonicDefenseStudio />}
          {activeTab === "ai-depoison" && <AIModelDePoisonStudio />}
          {activeTab === "space-ground-qkd" && <SpaceGroundQKDStudio />}
          {activeTab === "drone-swarm-shield" && <KineticDroneShieldStudio />}
          {activeTab === "subsea-cable" && <SubseaCableStudio />}
          {activeTab === "neural-bci" && <NeuralBCIStudio />}
          {activeTab === "intergrid-failover" && <InterGridFailoverStudio />}
          {activeTab === "telecom-5g" && <Telecom5GSliceStudio />}
          {activeTab === "orbital-laser" && <OrbitalLaserMeshStudio />}
          {activeTab === "ai-immune" && <AIImmuneDefenseStudio />}
          {activeTab === "firmware-attestation" && <FirmwareAttestationStudio />}
          {activeTab === "industrial-scada" && <IndustrialSCADAShieldStudio />}
          {activeTab === "regulatory-commander" && <RegulatoryIncidentCommanderStudio />}
          {activeTab === "micro-hotpatch" && <MicroHotpatchStudio />}
          {activeTab === "cas-redteam" && <CASRedTeamStudio />}
          {activeTab === "apt-attribution" && <APTAttributionCenter />}
          {activeTab === "cloud-forensics" && <CloudForensicsVault />}
          {activeTab === "crossplane-mesh" && <CrossPlaneMeshStudio />}
          {activeTab === "kyber-mesh-vpn" && <KyberMeshVPNStudio />}
          {activeTab === "labyrinth-honeynet" && <LabyrinthHoneynetStudio />}
          {activeTab === "airgap-llm-guard" && <AirGapLLMGuardStudio />}
          {activeTab === "deobfuscator" && <SymbolicDeobfuscatorStudio />}
          {activeTab === "workload-identity" && <WorkloadIdentityStudio />}
          {activeTab === "hunting-swarm" && <ThreatHuntingSwarmStudio />}
          {activeTab === "canary-fabric" && <CanaryFabricCenter />}
          {activeTab === "hardware-enclave" && <HardwareEnclaveStudio />}
          {activeTab === "web3-security" && <Web3SecurityStudio />}
          {activeTab === "sdn-shield" && <SDNShieldStudio />}
          {activeTab === "darkweb-radar" && <DarkWebRadarCenter />}
          {activeTab === "zkp-compliance" && <ZKPComplianceStudio />}
          {activeTab === "d3fend-matrix" && <D3FENDMatrixViewer />}
          {activeTab === "ai-spm" && <AISPMCommandCenter />}
          {activeTab === "kms-hsm" && <KMSHSMStudio />}
          {activeTab === "bloodhound" && <BloodHoundStudio />}
          {activeTab === "forensics" && <ForensicsLab />}
          {activeTab === "api-shield" && <APIShieldCenter />}
          {activeTab === "adversary-emulation" && <AdversaryEmulationStudio />}
          {activeTab === "iac-drift" && <IaCDriftEngine />}
          {activeTab === "sbom-vex" && <SBOMVexStudio />}
          {activeTab === "itdr" && <ITDRCommandCenter />}
          {activeTab === "cart-paths" && <CARTHub />}
          {activeTab === "ai-soc" && <AISOCCommandCenter />}
          {activeTab === "threat-hunting" && <ThreatHuntingStudio />}
          {activeTab === "anti-ransomware" && <AntiRansomwareShield />}
          {activeTab === "dspm" && <DSPMHub />}
          {activeTab === "cti-hub" && <CTIHub />}
          {activeTab === "enterprise" && <EnterpriseSecurityHub />}
          {activeTab === "enclave" && <ZeroEgressEnclave />}
          {activeTab === "threat-modeling" && <ThreatModelingStudio />}
          {activeTab === "quantum-safe" && <QuantumSafeStudio />}
          {activeTab === "ebpf-telemetry" && <EBPFTelemetryMonitor />}
          {activeTab === "cspm" && <CSPMHub />}
          {activeTab === "supply-chain" && <SupplyChainStudio />}
          {activeTab === "ztna" && <ZTNAManager />}
          {activeTab === "adversary-matrix" && <AdversaryMatrixViewer />}
          {activeTab === "easm" && <EASMHunter />}
          {activeTab === "consensus" && <AIConsensusArena />}
          {activeTab === "deep-analysis" && <DeepAnalysisPanel />}
          {activeTab === "detonation" && <DetonationChamber />}
          {activeTab === "rules" && <ThreatRuleSynthesizer />}
          {activeTab === "deception" && <HoneypotCenter />}
          {activeTab === "defense-grid" && <DefenseGridMonitor />}
          {activeTab === "cyber-range" && <CyberRangeArena />}
          {activeTab === "incidents" && <IncidentCenter />}
          {activeTab === "observability" && <ObservabilityDashboard />}
          {activeTab === "posture" && <SecurityPosture />}
          {activeTab === "copilot" && <AICopilot />}
          {activeTab === "intel" && <IntelligenceHub />}
          {activeTab === "redteam" && <RedTeamPanel />}
          {activeTab === "schedules" && <ScheduleManager />}
          {activeTab === "asm" && <ASMTimeline />}
          {activeTab === "autofix" && <AutoFixPanel />}
          {activeTab === "compliance" && <ComplianceCenter />}
          {activeTab === "health" && <SystemHealth />}
          {activeTab === "threats" && <ThreatFeed />}
          {activeTab === "warroom" && <WarRoom />}
        </div>
      </div>
    </main>
  );
}
