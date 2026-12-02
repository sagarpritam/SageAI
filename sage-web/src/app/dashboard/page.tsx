"use client";

import { useState } from "react";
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
import { DashboardOverview } from "@/components/DashboardOverview";
import { ScheduleManager } from "@/components/ScheduleManager";
import { ASMTimeline } from "@/components/ASMTimeline";
import { AutoFixPanel } from "@/components/AutoFixPanel";
import { AICopilot } from "@/components/AICopilot";
import { IntelligenceHub } from "@/components/IntelligenceHub";
import { RedTeamPanel } from "@/components/RedTeamPanel";
import { ComplianceCenter } from "@/components/ComplianceCenter";
import { SystemHealth } from "@/components/SystemHealth";
import { ThreatFeed } from "@/components/ThreatFeed";
import { SecurityPosture } from "@/components/SecurityPosture";
import { WarRoom } from "@/components/WarRoom";
import { ObservabilityDashboard } from "@/components/ObservabilityDashboard";
import { HoneypotCenter } from "@/components/HoneypotCenter";
import { AIConsensusArena } from "@/components/AIConsensusArena";
import { DeepAnalysisPanel } from "@/components/DeepAnalysisPanel";
import { DetonationChamber } from "@/components/DetonationChamber";
import { ThreatRuleSynthesizer } from "@/components/ThreatRuleSynthesizer";
import { IncidentCenter } from "@/components/IncidentCenter";
import { DefenseGridMonitor } from "@/components/DefenseGridMonitor";
import { CyberRangeArena } from "@/components/CyberRangeArena";
import { EnterpriseSecurityHub } from "@/components/EnterpriseSecurityHub";
import { ZeroEgressEnclave } from "@/components/ZeroEgressEnclave";
import { ThreatModelingStudio } from "@/components/ThreatModelingStudio";
import { QuantumSafeStudio } from "@/components/QuantumSafeStudio";
import { EBPFTelemetryMonitor } from "@/components/EBPFTelemetryMonitor";
import { CSPMHub } from "@/components/CSPMHub";
import { SupplyChainStudio } from "@/components/SupplyChainStudio";
import { ZTNAManager } from "@/components/ZTNAManager";
import { AdversaryMatrixViewer } from "@/components/AdversaryMatrixViewer";
import { EASMHunter } from "@/components/EASMHunter";
import { AISOCCommandCenter } from "@/components/AISOCCommandCenter";
import { ThreatHuntingStudio } from "@/components/ThreatHuntingStudio";
import { AntiRansomwareShield } from "@/components/AntiRansomwareShield";
import { DSPMHub } from "@/components/DSPMHub";
import { CTIHub } from "@/components/CTIHub";
import { AdversaryEmulationStudio } from "@/components/AdversaryEmulationStudio";
import { IaCDriftEngine } from "@/components/IaCDriftEngine";
import { SBOMVexStudio } from "@/components/SBOMVexStudio";
import { ITDRCommandCenter } from "@/components/ITDRCommandCenter";
import { CARTHub } from "@/components/CARTHub";
import { AISPMCommandCenter } from "@/components/AISPMCommandCenter";
import { KMSHSMStudio } from "@/components/KMSHSMStudio";
import { BloodHoundStudio } from "@/components/BloodHoundStudio";
import { ForensicsLab } from "@/components/ForensicsLab";
import { APIShieldCenter } from "@/components/APIShieldCenter";
import { Web3SecurityStudio } from "@/components/Web3SecurityStudio";
import { SDNShieldStudio } from "@/components/SDNShieldStudio";
import { DarkWebRadarCenter } from "@/components/DarkWebRadarCenter";
import { ZKPComplianceStudio } from "@/components/ZKPComplianceStudio";
import { D3FENDMatrixViewer } from "@/components/D3FENDMatrixViewer";
import { HardwareEnclaveStudio } from "@/components/HardwareEnclaveStudio";
import { ThreatHuntingSwarmStudio } from "@/components/ThreatHuntingSwarmStudio";
import { CanaryFabricCenter } from "@/components/CanaryFabricCenter";
import { SymbolicDeobfuscatorStudio } from "@/components/SymbolicDeobfuscatorStudio";
import { WorkloadIdentityStudio } from "@/components/WorkloadIdentityStudio";
import { MicroHotpatchStudio } from "@/components/MicroHotpatchStudio";
import { CASRedTeamStudio } from "@/components/CASRedTeamStudio";
import { APTAttributionCenter } from "@/components/APTAttributionCenter";
import { CloudForensicsVault } from "@/components/CloudForensicsVault";
import { CrossPlaneMeshStudio } from "@/components/CrossPlaneMeshStudio";
import { KyberMeshVPNStudio } from "@/components/KyberMeshVPNStudio";
import { LabyrinthHoneynetStudio } from "@/components/LabyrinthHoneynetStudio";
import { AirGapLLMGuardStudio } from "@/components/AirGapLLMGuardStudio";
import { FirmwareAttestationStudio } from "@/components/FirmwareAttestationStudio";
import { IndustrialSCADAShieldStudio } from "@/components/IndustrialSCADAShieldStudio";
import { RegulatoryIncidentCommanderStudio } from "@/components/RegulatoryIncidentCommanderStudio";
import { Telecom5GSliceStudio } from "@/components/Telecom5GSliceStudio";
import { OrbitalLaserMeshStudio } from "@/components/OrbitalLaserMeshStudio";
import { AIImmuneDefenseStudio } from "@/components/AIImmuneDefenseStudio";
import { SubseaCableStudio } from "@/components/SubseaCableStudio";
import { NeuralBCIStudio } from "@/components/NeuralBCIStudio";
import { InterGridFailoverStudio } from "@/components/InterGridFailoverStudio";
import { AIModelDePoisonStudio } from "@/components/AIModelDePoisonStudio";
import { SpaceGroundQKDStudio } from "@/components/SpaceGroundQKDStudio";
import { KineticDroneShieldStudio } from "@/components/KineticDroneShieldStudio";
import { NeuromorphicSNNStudio } from "@/components/NeuromorphicSNNStudio";
import { DeepSpaceLaserStudio } from "@/components/DeepSpaceLaserStudio";
import { HypersonicDefenseStudio } from "@/components/HypersonicDefenseStudio";
import { PhotonicQuantumStudio } from "@/components/PhotonicQuantumStudio";
import { GeomagneticShieldStudio } from "@/components/GeomagneticShieldStudio";
import { HAPSStratosphereStudio } from "@/components/HAPSStratosphereStudio";
import { MarineSonarStudio } from "@/components/MarineSonarStudio";
import { OrbitalDebrisStudio } from "@/components/OrbitalDebrisStudio";
import { AirgapExploitStudio } from "@/components/AirgapExploitStudio";
import { NeutrinoArrayStudio } from "@/components/NeutrinoArrayStudio";
import { CognitiveEWStudio } from "@/components/CognitiveEWStudio";
import { AtomicClockStudio } from "@/components/AtomicClockStudio";
import { GravitationalSeismicStudio } from "@/components/GravitationalSeismicStudio";
import { CounterQuantumStudio } from "@/components/CounterQuantumStudio";
import { PlasmaShieldStudio } from "@/components/PlasmaShieldStudio";
import { CisLunarRelayStudio } from "@/components/CisLunarRelayStudio";
import { MuonTomographyStudio } from "@/components/MuonTomographyStudio";
import { AntimatterContainmentStudio } from "@/components/AntimatterContainmentStudio";
import { RedTeamClusterStudio } from "@/components/RedTeamClusterStudio";
import { SolarSailLaserStudio } from "@/components/SolarSailLaserStudio";
import { MagnetosphereDynamoStudio } from "@/components/MagnetosphereDynamoStudio";
import { MantleGeoneutrinoStudio } from "@/components/MantleGeoneutrinoStudio";
import { QuantumGravitationalStudio } from "@/components/QuantumGravitationalStudio";
import { TachyonHorizonStudio } from "@/components/TachyonHorizonStudio";
import { SingularityContainmentStudio } from "@/components/SingularityContainmentStudio";
import { ClusterFederationStudio } from "@/components/ClusterFederationStudio";
import { DarkEnergyStudio } from "@/components/DarkEnergyStudio";
import { CasimirVacuumStudio } from "@/components/CasimirVacuumStudio";
import { AnyonBraidingStudio } from "@/components/AnyonBraidingStudio";
import { QKDSpaceMeshStudio } from "@/components/QKDSpaceMeshStudio";
import { DeSitterRepulsionStudio } from "@/components/DeSitterRepulsionStudio";
import { CalabiYauModuliStudio } from "@/components/CalabiYauModuliStudio";
import { CauchyChronologyStudio } from "@/components/CauchyChronologyStudio";
import { HyperspectralInterceptorStudio } from "@/components/HyperspectralInterceptorStudio";
import { EverettBranchStudio } from "@/components/EverettBranchStudio";
import { ERBridgeSiphonStudio } from "@/components/ERBridgeSiphonStudio";
import { FalseVacuumShieldStudio } from "@/components/FalseVacuumShieldStudio";
import { OrbitalHPMStudio } from "@/components/OrbitalHPMStudio";
import { InflatonReheatingStudio } from "@/components/InflatonReheatingStudio";
import { RandallSundrumStudio } from "@/components/RandallSundrumStudio";
import { CosmicCensorshipStudio } from "@/components/CosmicCensorshipStudio";
import { DeepCrustalMHDStudio } from "@/components/DeepCrustalMHDStudio";
import { RyuTakayanagiStudio } from "@/components/RyuTakayanagiStudio";
import { DBraneTadpoleStudio } from "@/components/DBraneTadpoleStudio";
import { NovikovGeodesicStudio } from "@/components/NovikovGeodesicStudio";
import { MHDPlasmaStealthStudio } from "@/components/MHDPlasmaStealthStudio";
import { AsymptoticSafetyStudio } from "@/components/AsymptoticSafetyStudio";
import { HoravaLifshitzStudio } from "@/components/HoravaLifshitzStudio";
import { CentesimalQuantumGravityStudio } from "@/components/CentesimalQuantumGravityStudio";
import { MagnetoInertialFusionStudio } from "@/components/MagnetoInertialFusionStudio";
import TeleparallelGravityStudio from "@/components/TeleparallelGravityStudio";
import SpinFoamStudio from "@/components/SpinFoamStudio";
import NonCommutativeSpacetimeStudio from "@/components/NonCommutativeSpacetimeStudio";
import AntimatterFusionStudio from "@/components/AntimatterFusionStudio";
import StringFieldTheoryStudio from "@/components/StringFieldTheoryStudio";
import MirrorSymmetryStudio from "@/components/MirrorSymmetryStudio";
import FibonacciAnyonStudio from "@/components/FibonacciAnyonStudio";
import MonopoleBatteryStudio from "@/components/MonopoleBatteryStudio";
import MTheoryG2Studio from "@/components/MTheoryG2Studio";
import HaPPYHolographicStudio from "@/components/HaPPYHolographicStudio";
import KTheoryDBraneStudio from "@/components/KTheoryDBraneStudio";
import KugelblitzHawkingStudio from "@/components/KugelblitzHawkingStudio";
import AmplituhedronScatteringStudio from "@/components/AmplituhedronScatteringStudio";
import TwistorHolonomyStudio from "@/components/TwistorHolonomyStudio";
import CausalSetLatticeStudio from "@/components/CausalSetLatticeStudio";
import SchwingerVacuumStudio from "@/components/SchwingerVacuumStudio";
import ChernSimonsTQFTStudio from "@/components/ChernSimonsTQFTStudio";
import QuantumExtremalIslandStudio from "@/components/QuantumExtremalIslandStudio";
import GeometricLanglandsStudio from "@/components/GeometricLanglandsStudio";
import AlcubierreLentzWarpStudio from "@/components/AlcubierreLentzWarpStudio";
import CelestialHolographyStudio from "@/components/CelestialHolographyStudio";
import NonInvertibleSymTFTStudio from "@/components/NonInvertibleSymTFTStudio";
import ConformalBootstrapStudio from "@/components/ConformalBootstrapStudio";
import AxionHaloscopeStudio from "@/components/AxionHaloscopeStudio";
import SwamplandWGCStudio from "@/components/SwamplandWGCStudio";
import SYKChaosStudio from "@/components/SYKChaosStudio";
import TMFCohomologyStudio from "@/components/TMFCohomologyStudio";
import ErgosphereSpinStudio from "@/components/ErgosphereSpinStudio";
import ComplexityHolographyStudio from "@/components/ComplexityHolographyStudio";
import CarrollianHolographyStudio from "@/components/CarrollianHolographyStudio";
import ModularBootstrapStudio from "@/components/ModularBootstrapStudio";
import CasimirSagnacStudio from "@/components/CasimirSagnacStudio";
import JTWormholeStudio from "@/components/JTWormholeStudio";
import DSStaticPatchStudio from "@/components/DSStaticPatchStudio";
import HigherFormTwoGroupStudio from "@/components/HigherFormTwoGroupStudio";
import UnruhRindlerStudio from "@/components/UnruhRindlerStudio";
import MatrixBFSSFuzzballStudio from "@/components/MatrixBFSSFuzzballStudio";
import CFTDefectBCFTStudio from "@/components/CFTDefectBCFTStudio";
import EntanglementWedgeStudio from "@/components/EntanglementWedgeStudio";
import BlochSchwingerStudio from "@/components/BlochSchwingerStudio";
import MERATensorRenormStudio from "@/components/MERATensorRenormStudio";
import AlgebraicQFTHaagStudio from "@/components/AlgebraicQFTHaagStudio";
import SkyrmionInstantonStudio from "@/components/SkyrmionInstantonStudio";
import TimeCrystalPowerStudio from "@/components/TimeCrystalPowerStudio";
import SubfactorJonesPlanarStudio from "@/components/SubfactorJonesPlanarStudio";
import BVBRSTCohomologyStudio from "@/components/BVBRSTCohomologyStudio";
import PAdicHolographyStudio from "@/components/PAdicHolographyStudio";
import SpinCaloritronicPowerStudio from "@/components/SpinCaloritronicPowerStudio";
import ToposGrothendieckStudio from "@/components/ToposGrothendieckStudio";
import MotivicGaloisStudio from "@/components/MotivicGaloisStudio";
import ResurgenceTransseriesStudio from "@/components/ResurgenceTransseriesStudio";
import BerryCurvaturePowerStudio from "@/components/BerryCurvaturePowerStudio";
import FactorizationHomologyStudio from "@/components/FactorizationHomologyStudio";
import CondensedLiquidMathStudio from "@/components/CondensedLiquidMathStudio";
import DerivedShiftedSymplecticStudio from "@/components/DerivedShiftedSymplecticStudio";
import QuantumThermoelectricPowerStudio from "@/components/QuantumThermoelectricPowerStudio";
import HitchinModuliStudio from "@/components/HitchinModuliStudio";
import GeometricSatakeStudio from "@/components/GeometricSatakeStudio";
import HomotopyUnivalenceStudio from "@/components/HomotopyUnivalenceStudio";
import TwistedSupergridPowerStudio from "@/components/TwistedSupergridPowerStudio";
import ChromaticMoravaStudio from "@/components/ChromaticMoravaStudio";
import FukayaFloerStudio from "@/components/FukayaFloerStudio";
import OperadicBarCobarStudio from "@/components/OperadicBarCobarStudio";
import KagomeSupergridPowerStudio from "@/components/KagomeSupergridPowerStudio";
import ClusterAssociahedronStudio from "@/components/ClusterAssociahedronStudio";
import QuantumYangianStudio from "@/components/QuantumYangianStudio";
import InfinityCobordismStudio from "@/components/InfinityCobordismStudio";
import AltermagneticSupergridPowerStudio from "@/components/AltermagneticSupergridPowerStudio";
import KhovanovFoamStudio from "@/components/KhovanovFoamStudio";
import SpectralSchemeStudio from "@/components/SpectralSchemeStudio";
import QuantumCohomologyStudio from "@/components/QuantumCohomologyStudio";
import WeylSupergridPowerStudio from "@/components/WeylSupergridPowerStudio";
import DonaldsonThomasStudio from "@/components/DonaldsonThomasStudio";
import FloerNovikovStudio from "@/components/FloerNovikovStudio";
import BeilinsonDrinfeldStudio from "@/components/BeilinsonDrinfeldStudio";
import MajoranaSupergridPowerStudio from "@/components/MajoranaSupergridPowerStudio";
import SeibergWittenStudio from "@/components/SeibergWittenStudio";
import HeegaardFloerStudio from "@/components/HeegaardFloerStudio";
import GeometricSatakeAffineStudio from "@/components/GeometricSatakeAffineStudio";
import DiamagneticSupergridPowerStudio from "@/components/DiamagneticSupergridPowerStudio";
import G2OctonionicStudio from "@/components/G2OctonionicStudio";
import AzumayaBrauerStudio from "@/components/AzumayaBrauerStudio";
import CardyBoundaryCftStudio from "@/components/CardyBoundaryCftStudio";
import HydrideMegabarSupergridStudio from "@/components/HydrideMegabarSupergridStudio";
import Spin7CayleyStudio from "@/components/Spin7CayleyStudio";
import VoevodskyMotivicStudio from "@/components/VoevodskyMotivicStudio";
import TwistedKTheoryStudio from "@/components/TwistedKTheoryStudio";
import RydbergPolaritonSupergridStudio from "@/components/RydbergPolaritonSupergridStudio";
import UhlenbeckCompactnessStudio from "@/components/UhlenbeckCompactnessStudio";
import TaubesVortexStudio from "@/components/TaubesVortexStudio";
import GrothendieckTeichmullerStudio from "@/components/GrothendieckTeichmullerStudio";
import GeodynamoTurbulentStudio from "@/components/GeodynamoTurbulentStudio";
import YauTianDonaldsonStudio from "@/components/YauTianDonaldsonStudio";
import DeligneLusztigStudio from "@/components/DeligneLusztigStudio";
import AtiyahSegalTQFTStudio from "@/components/AtiyahSegalTQFTStudio";
import MantleWadsleyiteStudio from "@/components/MantleWadsleyiteStudio";
import SimpsonHodgeStudio from "@/components/SimpsonHodgeStudio";
import CannonThurstonStudio from "@/components/CannonThurstonStudio";
import WaldhausenKTheoryStudio from "@/components/WaldhausenKTheoryStudio";
import ULVZWaveguideStudio from "@/components/ULVZWaveguideStudio";
import LurieToposStudio from "@/components/LurieToposStudio";
import GRRBaumFultonStudio from "@/components/GRRBaumFultonStudio";
import KazhdanLusztigStudio from "@/components/KazhdanLusztigStudio";
import ICBSolidificationStudio from "@/components/ICBSolidificationStudio";
import { KashiwaraMicrolocalStudio } from "@/components/KashiwaraMicrolocalStudio";
import { MacdonaldDAHAStudio } from "@/components/MacdonaldDAHAStudio";
import { GromovSymplecticStudio } from "@/components/GromovSymplecticStudio";
import { FLayerSlurryStudio } from "@/components/FLayerSlurryStudio";
import { FaltingsAlmostEtaleStudio } from "@/components/FaltingsAlmostEtaleStudio";
import { BeilinsonBernsteinStudio } from "@/components/BeilinsonBernsteinStudio";
import { ConnesKreimerStudio } from "@/components/ConnesKreimerStudio";
import { TangentCylinderJetStudio } from "@/components/TangentCylinderJetStudio";
import { ScholzePerfectoidStudio } from "@/components/ScholzePerfectoidStudio";
import { BorcherdsMoonshineStudio as BorcherdsMonsterMoonshineStudio } from "@/components/BorcherdsMoonshineStudio";
import { KontsevichMotivesStudio } from "@/components/KontsevichMotivesStudio";
import { InnermostInnerCoreStudio } from "@/components/InnermostInnerCoreStudio";
import { FarguesFontaineStudio } from "@/components/FarguesFontaineStudio";
import { VoevodskyBlochKatoStudio } from "@/components/VoevodskyBlochKatoStudio";
import { DonaldsonGaugeStudio } from "@/components/DonaldsonGaugeStudio";
import { CoupledDynasphereStudio } from "@/components/CoupledDynasphereStudio";
import { GaitsgoryLanglandsStudio } from "@/components/GaitsgoryLanglandsStudio";
import { WilesModularityStudio } from "@/components/WilesModularityStudio";
import { AtiyahSingerIndexStudio } from "@/components/AtiyahSingerIndexStudio";
import { GeomagneticFluxCapacitorStudio } from "@/components/GeomagneticFluxCapacitorStudio";
import { HirzebruchToddStudio } from "@/components/HirzebruchToddStudio";
import { WeilFrobeniusPurityStudio } from "@/components/WeilFrobeniusPurityStudio";
import { CyclicHomotopyStudio } from "@/components/CyclicHomotopyStudio";
import { BirkelandElectrojetStudio } from "@/components/BirkelandElectrojetStudio";
import { GrothendieckConjecturesStudio } from "@/components/GrothendieckConjecturesStudio";
import { HodgeDeligneStudio } from "@/components/HodgeDeligneStudio";
import { SerreTateLiftStudio } from "@/components/SerreTateLiftStudio";
import { SchumannCavityStudio } from "@/components/SchumannCavityStudio";
import { TateShafarevichStudio } from "@/components/TateShafarevichStudio";
import { BlochKatoTamagawaStudio } from "@/components/BlochKatoTamagawaStudio";
import { FontaineMazurStudio } from "@/components/FontaineMazurStudio";
import { PiezoSubductionStudio } from "@/components/PiezoSubductionStudio";
import { IharaGaloisBraidStudio } from "@/components/IharaGaloisBraidStudio";
import { ShimuraTaniyamaStudio } from "@/components/ShimuraTaniyamaStudio";
import { StarkRegulatorStudio } from "@/components/StarkRegulatorStudio";
import { ThermohalineSupergridStudio } from "@/components/ThermohalineSupergridStudio";
import { MazurEisensteinStudio } from "@/components/MazurEisensteinStudio";
import { RibetLevelLoweringStudio } from "@/components/RibetLevelLoweringStudio";
import { IwasawaMainConjectureStudio } from "@/components/IwasawaMainConjectureStudio";
import { StratosphericJetstreamStudio } from "@/components/StratosphericJetstreamStudio";
import { KatoEulerSystemStudio } from "@/components/KatoEulerSystemStudio";
import { GrossZagierHeegnerStudio } from "@/components/GrossZagierHeegnerStudio";
import { FaltingsMordellStudio } from "@/components/FaltingsMordellStudio";
import { MesosphericPlasmaStudio } from "@/components/MesosphericPlasmaStudio";
import { SzpiroAbcHeightStudio } from "@/components/SzpiroAbcHeightStudio";
import { AndreOortShimuraStudio } from "@/components/AndreOortShimuraStudio";
import { ArthurEndoscopyStudio } from "@/components/ArthurEndoscopyStudio";
import { ThermosphericDynamoStudio } from "@/components/ThermosphericDynamoStudio";
import { JacquetLanglandsStudio } from "@/components/JacquetLanglandsStudio";
import { BeilinsonRegulatorStudio } from "@/components/BeilinsonRegulatorStudio";
import { MilnorKTheoryStudio } from "@/components/MilnorKTheoryStudio";
import { ExosphericGeocoronaStudio } from "@/components/ExosphericGeocoronaStudio";
import { KollarBirkarStudio } from "@/components/KollarBirkarStudio";
import { PerelmanWEntropyStudio } from "@/components/PerelmanWEntropyStudio";
import { KontsevichWallStudio } from "@/components/KontsevichWallStudio";
import { VanAllenBeltStudio } from "@/components/VanAllenBeltStudio";
import { NakajimaQuiverStudio } from "@/components/NakajimaQuiverStudio";
import { PandharipandeThomasStudio } from "@/components/PandharipandeThomasStudio";
import { JoyceSongHallStudio } from "@/components/JoyceSongHallStudio";
import { RingCurrentAlfvenStudio } from "@/components/RingCurrentAlfvenStudio";
import { MaulikOkounkovStudio } from "@/components/MaulikOkounkovStudio";
import { BridgelandStabilityStudio } from "@/components/BridgelandStabilityStudio";
import { GetzlerKapranovStudio } from "@/components/GetzlerKapranovStudio";
import { MagnetotailPlasmoidStudio } from "@/components/MagnetotailPlasmoidStudio";
import { CostelloBvRenormStudio } from "@/components/CostelloBvRenormStudio";
import { ShiftedSymplecticStudio } from "@/components/ShiftedSymplecticStudio";
import { GaitsgoryRozenblyumStudio } from "@/components/GaitsgoryRozenblyumStudio";
import { MagnetopauseVortexStudio } from "@/components/MagnetopauseVortexStudio";
import { KapustinWittenStudio } from "@/components/KapustinWittenStudio";
import { BenZviNadlerStudio } from "@/components/BenZviNadlerStudio";
import { KhovanovTangleStudio } from "@/components/KhovanovTangleStudio";
import { PolarCuspFunnelStudio } from "@/components/PolarCuspFunnelStudio";
import { WebsterKlrStudio } from "@/components/WebsterKlrStudio";
import { SoergelBimoduleStudio } from "@/components/SoergelBimoduleStudio";
import { ChuangRouquierStudio } from "@/components/ChuangRouquierStudio";
import { AuroralAkrMaserStudio } from "@/components/AuroralAkrMaserStudio";
import { LusztigCanonicalStudio } from "@/components/LusztigCanonicalStudio";
import { KashiwaraCrystalStudio } from "@/components/KashiwaraCrystalStudio";
import { FominZelevinskyStudio } from "@/components/FominZelevinskyStudio";
import { AuroralElectrojetStudio } from "@/components/AuroralElectrojetStudio";
import { KacMoodyAffineStudio } from "@/components/KacMoodyAffineStudio";
import { FrenkelVoaStudio } from "@/components/FrenkelVoaStudio";
import { BorcherdsMoonshineStudio as Wave77BorcherdsMoonshineStudio } from "@/components/BorcherdsMoonshineStudio";
import { PlasmapauseWhistlerStudio } from "@/components/PlasmapauseWhistlerStudio";
import { ChiralDeRhamStudio } from "@/components/ChiralDeRhamStudio";
import { BdChiralOperadStudio } from "@/components/BdChiralOperadStudio";
import { PolarWindOutflowStudio } from "@/components/PolarWindOutflowStudio";
import { KapustinOrlovBModelStudio } from "@/components/KapustinOrlovBModelStudio";
import { TelemanCohftStudio } from "@/components/TelemanCohftStudio";
import { GiventalRMatrixStudio } from "@/components/GiventalRMatrixStudio";
import { IonosphericAlfvenResonatorStudio } from "@/components/IonosphericAlfvenResonatorStudio";
import { DubrovinFrobeniusStudio } from "@/components/DubrovinFrobeniusStudio";
import { OkounkovPandharipandeStudio } from "@/components/OkounkovPandharipandeStudio";
import { MaulikNekovarStudio } from "@/components/MaulikNekovarStudio";
import { TelluricCurrentSupergridStudio } from "@/components/TelluricCurrentSupergridStudio";
import { KontsevichManinGwStudio } from "@/components/KontsevichManinGwStudio";
import { BehrendFantechiStudio } from "@/components/BehrendFantechiStudio";
import { GraberPandharipandeStudio } from "@/components/GraberPandharipandeStudio";
import { CmbCouplingSupergridStudio } from "@/components/CmbCouplingSupergridStudio";
import { FultonPandharipandeStudio } from "@/components/FultonPandharipandeStudio";
import { HarrisMorrisonStudio } from "@/components/HarrisMorrisonStudio";
import { VakilMurphyStudio } from "@/components/VakilMurphyStudio";
import { InnerCoreSuperrotationStudio } from "@/components/InnerCoreSuperrotationStudio";
import { KollarMoriBirationalStudio } from "@/components/KollarMoriBirationalStudio";
import { BchmFiniteGenStudio } from "@/components/BchmFiniteGenStudio";
import { KawamataKltStudio } from "@/components/KawamataKltStudio";
import { LithoPiezoSupergridStudio } from "@/components/LithoPiezoSupergridStudio";
import { MoriBendBreakStudio } from "@/components/MoriBendBreakStudio";
import { CampanaRcStudio } from "@/components/CampanaRcStudio";
import { DebarreFanoStudio } from "@/components/DebarreFanoStudio";
import { AbyssalSalinitySupergridStudio } from "@/components/AbyssalSalinitySupergridStudio";
import { IskovskikhManinStudio } from "@/components/IskovskikhManinStudio";
import { PukhlikovRigidityStudio } from "@/components/PukhlikovRigidityStudio";
import { CheltsovAlphaStudio } from "@/components/CheltsovAlphaStudio";
import { SupercriticalBrineStudio } from "@/components/SupercriticalBrineStudio";
import { FujitaOdakaDeltaStudio } from "@/components/FujitaOdakaDeltaStudio";
import { BlumLiuXuStudio } from "@/components/BlumLiuXuStudio";
import { DonaldsonFutakiStudio } from "@/components/DonaldsonFutakiStudio";
import { JetstreamKiteSupergridStudio } from "@/components/JetstreamKiteSupergridStudio";
import { ChenDonaldsonSunStudio } from "@/components/ChenDonaldsonSunStudio";
import { TianMabuchiStudio } from "@/components/TianMabuchiStudio";
import { BbjVariationalStudio } from "@/components/BbjVariationalStudio";
import { NoctilucentIceSupergridStudio } from "@/components/NoctilucentIceSupergridStudio";
import { SzekelyhidiCalabiStudio } from "@/components/SzekelyhidiCalabiStudio";
import { PaulTianCmStudio } from "@/components/PaulTianCmStudio";
import { LiXuVolumeStudio } from "@/components/LiXuVolumeStudio";
import { ThermosphericTidalStudio } from "@/components/ThermosphericTidalStudio";
import { HeinSunTangentStudio } from "@/components/HeinSunTangentStudio";
import { LiuXuCubicStudio } from "@/components/LiuXuCubicStudio";
import { AbbasiFanoStudio } from "@/components/AbbasiFanoStudio";
import { LymanAlphaSupergridStudio } from "@/components/LymanAlphaSupergridStudio";
import { ZhuangDestabilizationStudio } from "@/components/ZhuangDestabilizationStudio";
import { XuZhuangFgStudio } from "@/components/XuZhuangFgStudio";
import { HalpernLeistnerStudio } from "@/components/HalpernLeistnerStudio";
import { PlasmasheetReconnectionStudio } from "@/components/PlasmasheetReconnectionStudio";
import BirkarBabStudio from "@/components/BirkarBabStudio";
import HmxAccStudio from "@/components/HmxAccStudio";
import BchmMmpStudio from "@/components/BchmMmpStudio";
import MagnetosheathCascadeStudio from "@/components/MagnetosheathCascadeStudio";
import ShokurovRcStudio from "@/components/ShokurovRcStudio";
import SiuPlurigeneraStudio from "@/components/SiuPlurigeneraStudio";
import KawamataBpfStudio from "@/components/KawamataBpfStudio";
import BowShockFermiStudio from "@/components/BowShockFermiStudio";
import MoriBendStudio from "@/components/MoriBendStudio";
import ReidPagodaStudio from "@/components/ReidPagodaStudio";
import CortiRigidityStudio from "@/components/CortiRigidityStudio";
import ForeshockWhistlerStudio from "@/components/ForeshockWhistlerStudio";
import SarkisovLinkStudio from "@/components/SarkisovLinkStudio";
import IskovskikhManinQuarticStudio from "@/components/IskovskikhManinStudio";
import ClemensGriffithsStudio from "@/components/ClemensGriffithsStudio";
import SolarWindIcmeStudio from "@/components/SolarWindIcmeStudio";
import ArtinMumfordStudio from "@/components/ArtinMumfordStudio";
import VoisinCh0Studio from "@/components/VoisinCh0Studio";
import CtPirutkaStudio from "@/components/CtPirutkaStudio";
import HeliopausePickupStudio from "@/components/HeliopausePickupStudio";
import SchreiederTorsionStudio from "@/components/SchreiederTorsionStudio";
import KtSpecializationStudio from "@/components/KtSpecializationStudio";
import NicaiseShinderStudio from "@/components/NicaiseShinderStudio";
import InterstellarBowWaveStudio from "@/components/InterstellarBowWaveStudio";
import KuznetsovHpdStudio from "@/components/KuznetsovHpdStudio";
import AddingtonThomasStudio from "@/components/AddingtonThomasStudio";
import HassettNlStudio from "@/components/HassettNlStudio";
import HeliotailLymanStudio from "@/components/HeliotailLymanStudio";
import BayerMacriStudio from "@/components/BayerMacriStudio";
import PpzK3Studio from "@/components/PpzK3Studio";
import DebarreGmStudio from "@/components/DebarreGmStudio";
import InterstellarDustLorentzStudio from "@/components/InterstellarDustLorentzStudio";
import OgradyHkStudio from "@/components/OgradyHkStudio";
import BbfFormStudio from "@/components/BbfFormStudio";
import MarkmanTorelliStudio from "@/components/MarkmanTorelliStudio";
import CosmicRayModulationStudio from "@/components/CosmicRayModulationStudio";
import VerbitskyTorelliStudio from "@/components/VerbitskyTorelliStudio";
import HuybrechtsMukaiStudio from "@/components/HuybrechtsMukaiStudio";
import YauCalabiStudio from "@/components/YauCalabiStudio";
import OortCloudLensingStudio from "@/components/OortCloudLensingStudio";
import PerelmanRicciFlowStudio from "@/components/PerelmanRicciFlowStudio";
import GromovWittenStudio from "@/components/GromovWittenStudio";
import QuillenDeterminantStudio from "@/components/QuillenDeterminantStudio";
import CoreMantleSeebeckStudio from "@/components/CoreMantleSeebeckStudio";
import KontsevichDeformationStudio from "@/components/KontsevichDeformationStudio";
import NovikovShubinStudio from "@/components/NovikovShubinStudio";
import ApsEtaFirewallStudio from "@/components/ApsEtaFirewallStudio";
import MagnetoAcousticSolitonStudio from "@/components/MagnetoAcousticSolitonStudio";
import LanglandsAutomorphicStudio from "@/components/LanglandsAutomorphicStudio";
import CalabiYauMirrorStudio from "@/components/CalabiYauMirrorStudio";
import ConnesSpectralStudio from "@/components/ConnesSpectralStudio";
import GravitationalPhononStudio from "@/components/GravitationalPhononStudio";
import FibonacciAnyonBraidingStudio from "@/components/FibonacciAnyonBraidingStudio";
import BggCategoryOStudio from "@/components/BggCategoryOStudio";
import CryogenicFluxQubitStudio from "@/components/CryogenicFluxQubitStudio";
import MajoranaZeroModePowerStudio from "@/components/MajoranaZeroModePowerStudio";
import MultiCloudClusterStudio from "@/components/MultiCloudClusterStudio";
import RevOpsPipelineStudio from "@/components/RevOpsPipelineStudio";
import RedBlueWarDrillStudio from "@/components/RedBlueWarDrillStudio";
import SocPlaybookStudio from "@/components/SocPlaybookStudio";
import BoardDossierStudio from "@/components/BoardDossierStudio";
import EbpfPolicyAndSoc2Studio from "@/components/EbpfPolicyAndSoc2Studio";
import EnterprisePlatformSuiteStudio from "@/components/EnterprisePlatformSuiteStudio";
import SeriesAScaleStudio from "@/components/SeriesAScaleStudio";
import GlobalScaleSyndicateStudio from "@/components/GlobalScaleSyndicateStudio";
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

export default function DashboardPage() {
  const [activeTab, setActiveTab] = useState<TabId>("overview");
  const [selectedCategory, setSelectedCategory] = useState<"all" | "core" | "cloud" | "offensive" | "frontier">("all");
  const [searchQuery, setSearchQuery] = useState("");

  const filteredTabs = tabs.filter((tab) => {
    if (selectedCategory === "core" && !CORE_TAB_IDS.has(tab.id)) return false;
    if (selectedCategory === "cloud" && !CLOUD_TAB_IDS.has(tab.id)) return false;
    if (selectedCategory === "offensive" && !OFFENSIVE_TAB_IDS.has(tab.id)) return false;
    if (
      selectedCategory === "frontier" &&
      (CORE_TAB_IDS.has(tab.id) || CLOUD_TAB_IDS.has(tab.id) || OFFENSIVE_TAB_IDS.has(tab.id))
    )
      return false;

    if (searchQuery.trim()) {
      const q = searchQuery.toLowerCase();
      return tab.label.toLowerCase().includes(q) || tab.id.toLowerCase().includes(q);
    }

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
                  v{PLATFORM_VERSION} &bull; {PLATFORM_WAVES_RANGE} &bull; {PLATFORM_CAPABILITIES_COUNT} Capabilities
                </span>
              </div>
              <p className="text-xs text-zinc-500 font-mono">
                SageAI Sovereign Defense Grid &bull; {tabs.length} Active Modules &bull; 10-Pillar Orchestration
              </p>
            </div>
          </div>

          {/* Quick Search */}
          <div className="relative w-full sm:w-72">
            <Search className="w-4 h-4 text-zinc-400 absolute left-3 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              placeholder={`Search ${tabs.length} modules...`}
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
              { id: "all", label: "All Modules", count: tabs.length },
              { id: "core", label: "Core SOC & Ops", count: tabs.filter((t) => CORE_TAB_IDS.has(t.id)).length },
              { id: "cloud", label: "Cloud & Identity", count: tabs.filter((t) => CLOUD_TAB_IDS.has(t.id)).length },
              { id: "offensive", label: "Offensive & Deception", count: tabs.filter((t) => OFFENSIVE_TAB_IDS.has(t.id)).length },
              {
                id: "frontier",
                label: "Frontier Systems",
                count: tabs.filter(
                  (t) => !CORE_TAB_IDS.has(t.id) && !CLOUD_TAB_IDS.has(t.id) && !OFFENSIVE_TAB_IDS.has(t.id)
                ).length,
              },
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
          {activeTab === "borcherds-kac-moody-moonshine" && <Wave77BorcherdsMoonshineStudio />}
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
