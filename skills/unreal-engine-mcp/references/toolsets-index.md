# Unreal Engine 5.9 Built-In MCP Toolsets Index (119 Toolsets)

Every toolset below is natively registered in Unreal Engine 5.9 (`AllToolsets` + `ModelContextProtocol`) and callable via `describe_toolsets` → `describe_tools` → `call_tool` or `ue-ctl`.

## Editor UI & Direct Button Control (Zero-Screenshot)
- `SlateInspectorToolset.SlateInspectorToolset` — Playwright-style live Slate widget tree (`Snapshot`, `Observe`, `Unobserve`, `Click`, `FillForm`, `Drag`, `Type`, `KeyPress`, `GetUMGInfo`)
- `WidgetFinder.WidgetFinderSubsystem` — Locate Slate/editor widgets programmatically
- `WidgetExecutor.WidgetExecutorSubsystem` — Execute widget interactions directly
- `SlateDebugger.SlateDebuggerSubsystem` — Inspect Slate painting/events/invalidations
- `UMGEditor.WidgetBlueprintEditorSubsystem` — Author/edit UMG Widget Blueprints
- `UMGEditor.UMGDebuggerSubsystem` — Debug live UMG layouts
- `CommonUIToolset.CommonUIToolset` — CommonUI navigation & styling
- `MVVMToolset.MVVMToolset` — UI ViewModel bindings
- `WidgetStaticAnalysisToolset.WidgetStaticAnalysisToolset` — Audit UMG widgets

## Scripting, Console, Logs, Config & Automation
- `editor_toolset.toolsets.python_scripting.PythonScriptingTools` — Run live Unreal Python (`read_me`, `execute_python`, `search_symbols`, `get_symbol`)
- `Engine.ConsoleSubsystem` — `SearchCVars`, `SearchConsoleCommands`, `GetCVarValue`, `SetCVarValue`, `RunConsoleCommand`
- `Engine.LogSubsystem` — Read/query live Unreal Output Log
- `ToolsetRegistry.AgentSkillToolset` — Load Epic's built-in UE 5.9 editor skills
- `AIAssistantEditor.AIAssistantToolset` — Editor AI assistant hooks
- `AgentPluginToolset.AgentPluginToolset` — Agent plugin operations
- `ConfigSettingsToolset.ConfigSettingsToolset` — Read/edit `.ini` & Project/Editor settings
- `PluginToolset.PluginToolset` — Enable/disable/query plugins
- `LiveCodingToolset.LiveCodingToolset` — Trigger C++ Live Coding hot-reloads
- `FileSystemToolset.FileSystemToolset` — Project file operations
- `SourceControl.SourceControlHelpers` — VCS status/checkout/diff
- `AutomationTestToolset.AutomationTestToolset` — Run functional/automation tests
- `CheatsToolset.CheatsToolset` — PIE cheat commands

## Levels, Actors, World Partition & Assets
- `EditorToolset.ActorToolset` — Spawn, transform, inspect, organize actors
- `UnrealEd.EditorActorSubsystem` — Core editor actor subsystem operations
- `EditorToolset.LevelToolset` — Create/open/save maps & sublevels
- `Engine.WorldPartitionBlueprintLibrary` — World Partition cell & Data Layer control
- `EditorToolset.EditorAppToolset` — PIE Play/Stop, viewport camera, editor app state
- `EditorToolset.AssetToolset` — Import, search, duplicate, rename, save assets
- `EditorToolset.ObjectToolset` — Reflected `UObject` property read/write
- `EditorToolset.UndoHistoryToolset` — Undo/redo transaction history
- `FabToolset.FabToolset` — Browse & import Fab assets directly into the project
- `SceneCaptureToolset.SceneCaptureToolset` — Viewport/scene captures when visual verification is explicitly needed

## Geometry, Meshes, Materials & Textures
- `EditorToolset.PrimitiveToolset` — Primitive meshes & blockouts
- `EditorToolset.StaticMeshToolset` — Static mesh collision, LODs, materials, sockets
- `EditorToolset.SkeletalMeshToolset` — Skeletal mesh properties
- `SkeletalMeshEditor.SkeletalMeshEditorSubsystem` — Skeletal mesh editing
- `SkeletalMeshModelingTools.SkeletalMeshConversionSubsystem` — Mesh-to-skeletal conversion
- `EditorToolset.MaterialToolset` — Master materials & shader graphs
- `EditorToolset.MaterialInstanceToolset` — Material instance parameters
- `EditorToolset.TextureToolset` — Texture import/compression/settings
- `TextureGraphToolset.TextureGraphTools` — Procedural Texture Graph authoring
- `EditorToolset.CurveAtlasToolset` — Curve atlases
- `CustomizableObjectEditor.CustomizableObjectScriptingSubsystem` — Mutable character/object variants
- `ChaosClothAssetToolset.ChaosClothAssetToolset` — Chaos Cloth assets

## Blueprints, Gameplay, GAS, AI & Input
- `BlueprintToolsets.BlueprintToolset` — Blueprint classes, components, compile
- `BlueprintToolsets.BlueprintDslToolset` — Structured Blueprint graph DSL
- `editor_toolset.toolsets.blueprint_diff.BlueprintDiffTools` — Diff Blueprints
- `InputToolset.InputToolset` — Enhanced Input Actions & Mapping Contexts
- `GASToolsets.GameplayAbilityToolset` — Gameplay Abilities
- `GASToolsets.AttributeSetToolset` — GAS Attribute Sets
- `GASToolsets.GameplayCueToolset` — GAS Gameplay Cues
- `GASToolsets.AbilitySystemInspectorToolset` — Inspect live GAS state
- `GameplayTagsToolset.GameplayTagsToolset` — Manage Gameplay Tags
- `GameFeaturesToolset.GameFeaturesToolset` — Modular Game Features (Lyra-style)
- `AIModuleToolset.BehaviorTreeToolset` — Behavior Trees
- `AIModuleToolset.EnvironmentQueryToolset` — EQS queries
- `NavMeshToolset.NavMeshToolset` — Navigation mesh setup & rebuild
- `state_tree_toolset.state_tree.StateTreeToolset` — StateTree AI/logic graphs
- `WorldConditionsToolset.WorldConditionTools` — World Conditions
- `conversation_toolset.toolsets.conversation.ConversationTools` — Dialogue/Conversation graphs
- `DataRegistryToolset.DataRegistryTools` — Data Registries
- `EditorToolset.DataTableToolset`, `EditorToolset.DataAssetToolset`, `EditorToolset.CurveTableToolset`, `EditorToolset.StringTableToolset`, `EditorToolset.UserDefinedStructToolset`, `EditorToolset.UserDefinedEnumToolset`

## Animation, Rigging, Sequencer & Cinematics
- `AnimBlueprintToolset.AnimBlueprintDslToolset` — Animation Blueprints
- `IKRigEditor.IKRigToolset`, `IKRigEditor.IKRigSolverToolset`, `IKRigEditor.IKRetargeterToolset`, `IKRigEditor.IKRetargetOpToolset`, `IKRigEditor.IKRetargetEvaluationToolset` — IK Rig & retargeting (e.g. Mixamo → UE5 Mannequin)
- `animation_toolset.toolsets.controlrig.ControlRigTools`, `ControlRigEditor.ControlRigSequencerEditorLibrary` — Control Rig
- `AnimationAssistantToolset.SequencerDirectorToolset` — Sequencer directing
- `LevelSequenceEditor.LevelSequenceEditorSubsystem`, `LevelSequenceEditor.LevelSequenceEditorBlueprintLibrary` — Level Sequences
- `SequencerScripting.*` (10 extension toolsets) & `SequencerScriptingEditor.SequencerToolsFunctionLibrary` — Tracks, sections, bindings, keys, curves
- `SequencerAnimTools.SequencerAnimToolsEditorLibrary`, `SequenceValidator.SequenceValidatorSubsystem`, `TemplateSequenceEditor.TemplateSequenceEditorSubsystem`, `EaseCurveTool.EaseCurveToolSubsystem`, `MediaToolset.MediaToolset`

## Procedural Worlds (PCG), VFX (Niagara), Physics & Audio
- `PCGToolset.PCGToolset`, `PCGToolset.PCGSpatialToolset`, `PCGEditor.PCGEditorSubsystem` — Procedural Content Generation (terrain, scattering, maps)
- `NiagaraToolsets.NiagaraToolset_System`, `NiagaraToolset_Assets`, `NiagaraToolset_Blueprint`, `NiagaraToolset_Component`, `NiagaraToolset_Info` — Niagara VFX
- `PhysicsToolsets.PhysicsAssetToolset` — Physics assets & ragdolls
- `DataflowAgent.DataflowAgentToolset`, `DataflowEditor.DataflowScriptingSubsystem`, `OptimusScripting.DeformerGraphScriptingSubsystem` — Dataflow & Deformer graphs
- `MetaSoundToolset.MetaSoundAuthoringToolset`, `MetaSoundDiscoveryToolset`, `MetaSoundInspectionToolset`, `EditorToolset.SoundWaveToolset` — MetaSounds & Audio

## Profiling & Debugging
- `PerfToolset.GpuProfilerToolset`, `PerfToolset.CsvProfilerToolset`, `PerfToolset.MemoryToolset`, `PerfToolset.StatsToolset`
- `RewindDebuggerToolset.RewindDebuggerToolset`, `RewindDebuggerVLogToolset.RewindDebuggerVLogToolset`
