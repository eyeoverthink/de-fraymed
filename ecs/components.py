"""
DE-FRAYMED ECS Component Schemas
Pure data structures representing agent identity, memory, connectome, receipts, and media.
"""

from dataclasses import dataclass, field
import time
from typing import Dict, List, Set, Optional, Tuple, Any
from .core import Component

# Power-of-two bitmasks
MASK_IDENTITY          = 1 << 0   # 0x0001
MASK_PSYCHOLOGY        = 1 << 1   # 0x0002
MASK_TRAITS            = 1 << 2   # 0x0004
MASK_HEBBIAN_MEMORY    = 1 << 3   # 0x0008
MASK_FLYGNN_BRAIN      = 1 << 4   # 0x0010
MASK_MODEL_BINDING     = 1 << 5   # 0x0020
MASK_TOOL_GRANT        = 1 << 6   # 0x0040
MASK_RECEIPT_LEDGER    = 1 << 7   # 0x0080
MASK_STUDIO_MEDIA      = 1 << 8   # 0x0100
MASK_PHYSICS_BODY      = 1 << 9   # 0x0200
MASK_MICRO_EMOTION     = 1 << 10  # 0x0400
MASK_EMPATHY_GROUNDING = 1 << 11  # 0x0800
MASK_OBSIDIAN_VAULT    = 1 << 12  # 0x1000
MASK_RADAR_WOBBLE      = 1 << 13  # 0x2000
MASK_SHARED_MEMORY     = 1 << 14  # 0x4000
MASK_CONTENT_HARVESTER = 1 << 15  # 0x8000
MASK_MEDIA_CREATION    = 1 << 16  # 0x10000
MASK_HARDWARE_SPEC     = 1 << 17  # 0x20000
MASK_WORLD_CLASS_CREATIVE   = 1 << 18  # 0x040000
MASK_WORLD_CLASS_AI_APP     = 1 << 19  # 0x080000
MASK_WORLD_CLASS_DEV_OPS    = 1 << 20  # 0x100000
MASK_WORLD_CLASS_PUBLISHING = 1 << 21  # 0x200000
MASK_WORLD_CLASS_COMMERCE   = 1 << 22  # 0x400000
MASK_WORLD_CLASS_TELEMETRY  = 1 << 23  # 0x800000
MASK_WORLD_CLASS_TRENDS     = 1 << 24  # 0x1000000
MASK_WORLD_CLASS_TRIGGERS   = 1 << 25  # 0x2000000
MASK_WORLD_CLASS_PITCHES    = 1 << 26  # 0x4000000
MASK_USER_PERSONA           = 1 << 27  # 0x8000000
MASK_AESTHETIC_CULTURE      = 1 << 28  # 0x10000000
MASK_CINEMA_STUDIO          = 1 << 29  # 0x20000000
MASK_MULTI_REFERENCE_LOCK   = 1 << 30  # 0x40000000
MASK_SPATIAL_3D_PRINT       = 1 << 31  # 0x80000000


@dataclass
class IdentityComponent(Component):
    BITMASK = MASK_IDENTITY
    name: str
    slug: str
    archetype: str
    did: str = ""
    created_at: float = field(default_factory=time.time)


@dataclass
class PsychologicalComponent(Component):
    BITMASK = MASK_PSYCHOLOGY
    genius: str
    voice: str
    hook: str
    secret: str
    leak: str
    contradiction: str
    kill_switch: str = ""
    council_role: Optional[str] = None


@dataclass
class TraitVectorComponent(Component):
    BITMASK = MASK_TRAITS
    rigor: int = 70
    empathy: int = 60
    chaos: int = 40
    taste: int = 70
    speed: int = 60
    skepticism: int = 70


@dataclass
class BorrowEdge:
    from_token: str
    via_token: str
    output: str
    weight: float


@dataclass
class HebbianMemoryComponent(Component):
    BITMASK = MASK_HEBBIAN_MEMORY
    # (word, context) -> { output: weight }
    weights: Dict[Tuple[str, str], Dict[str, float]] = field(default_factory=dict)
    emoji_table: Dict[str, str] = field(default_factory=dict)
    borrow_edges: List[BorrowEdge] = field(default_factory=list)
    rules: List[Dict[str, Any]] = field(default_factory=list)


@dataclass
class FlyGNNBrainComponent(Component):
    BITMASK = MASK_FLYGNN_BRAIN
    # 1,000 neurons partitioned into 10 neuropils of 100 neurons each
    activations: List[float] = field(default_factory=lambda: [0.0] * 1000)
    neuropil_offsets: Dict[str, int] = field(default_factory=lambda: {
        "AL": 0, "MB": 100, "CX": 200, "VNC": 300, "SEZ": 400,
        "OL": 500, "PB": 600, "FB": 700, "EB": 800, "NO": 900
    })
    step_count: int = 0
    coherence: float = 0.71


@dataclass
class ModelBindingComponent(Component):
    BITMASK = MASK_MODEL_BINDING
    model_id: str = "hermes3:latest"
    temperature: float = 0.7
    top_p: float = 0.9
    num_ctx: int = 8192
    system_prompt: str = ""


@dataclass
class ToolGrantComponent(Component):
    BITMASK = MASK_TOOL_GRANT
    allowed_tools: Set[str] = field(default_factory=lambda: {
        "fraymus_list_personas",
        "fraymus_get_persona",
        "fraymus_compose_prompt",
        "fraymus_chat",
        "fraymus_generate_avatar",
        "fraymus_export_mender",
        "fraymus_spawn_team",
        "fraymus_self_model",
    })
    banned_ast_tokens: Set[str] = field(default_factory=lambda: {
        "os.system", "subprocess.Popen", "pickle.loads", "eval", "exec", "__import__", "open"
    })


@dataclass
class ReceiptRecord:
    asset_name: str
    sha256: str
    status: str  # SHIP, UNMUXED_FALLBACK, DEGRADED_OFFLINE
    signature: str
    timestamp: float = field(default_factory=time.time)


@dataclass
class ReceiptLedgerComponent(Component):
    BITMASK = MASK_RECEIPT_LEDGER
    receipts: List[ReceiptRecord] = field(default_factory=list)
    latest_hash: str = ""


@dataclass
class StudioMediaComponent(Component):
    BITMASK = MASK_STUDIO_MEDIA
    cast_profile_id: str = ""
    bone_count: int = 163
    speech_shapes: int = 14
    target_lufs: float = -14.0
    viseme_track: List[Dict[str, Any]] = field(default_factory=list)


@dataclass
class PhysicsBodyComponent(Component):
    BITMASK = MASK_PHYSICS_BODY
    x: float = 0.0
    y: float = 0.0
    z: float = 0.0
    vx: float = 0.0
    vy: float = 0.0
    vz: float = 0.0
    grounded: bool = True
    ragdoll: bool = False
    energy: float = 80.0


@dataclass
class EmotionTrigger:
    word: str
    emotion: str
    negated: bool = False


@dataclass
class MicroEmotionComponent(Component):
    """Stores 7-axis emotional scores, normalized distribution, valence, intensity, and triggers."""
    BITMASK = MASK_MICRO_EMOTION
    scores: Dict[str, float] = field(default_factory=lambda: {
        "joy": 0.0, "sadness": 0.0, "anger": 0.0, "fear": 0.0,
        "surprise": 0.0, "love": 0.0, "anxiety": 0.0
    })
    normalized: Dict[str, float] = field(default_factory=lambda: {
        "joy": 0.14, "sadness": 0.14, "anger": 0.14, "fear": 0.14,
        "surprise": 0.14, "love": 0.14, "anxiety": 0.14
    })
    primary: str = "neutral"
    secondary: str = "neutral"
    sentiment: float = 0.0   # Valence a in [-1.0, 1.0]
    intensity: float = 0.15  # Arousal d in [0.15, 1.0]
    confidence: float = 0.20 # Confidence c = max(normalized)
    sarcasm: bool = False
    triggers: List[EmotionTrigger] = field(default_factory=list)
    word_count: int = 0
    history: List[Dict[str, Any]] = field(default_factory=list)


@dataclass
class EmpatheticGroundingComponent(Component):
    """Tracks cross-turn conversational continuity threads and active somatic/grounding protocols."""
    BITMASK = MASK_EMPATHY_GROUNDING
    last_trigger: Optional[str] = None
    prior_trigger: Optional[str] = None
    continuity_thread: List[str] = field(default_factory=list)
    grounding_active: bool = False
    active_technique: Optional[str] = None
    grounding_count: int = 0


@dataclass
class ObsidianNoteRecord:
    title: str
    fingerprint: str
    primary_emotion: str
    sentiment: float
    intensity: float
    emotions: Dict[str, float]
    markdown_content: str
    created_at: float = field(default_factory=time.time)
    receipt_hash: str = ""


@dataclass
class ObsidianVaultComponent(Component):
    """Maintains sovereign offline Obsidian markdown notes with full YAML frontmatter."""
    BITMASK = MASK_OBSIDIAN_VAULT
    vault_name: str = "Obsidian Micro Vault"
    notes: List[ObsidianNoteRecord] = field(default_factory=list)
    tags: List[str] = field(default_factory=lambda: ["emotion", "obsidian", "fraymus", "nomad"])


@dataclass
class RadarWobbleComponent(Component):
    """Computes animated wobble perturbations, low-pass smoothing, and visual tokens for Studio."""
    BITMASK = MASK_RADAR_WOBBLE
    smoothed_scores: Dict[str, float] = field(default_factory=lambda: {
        "joy": 0.14, "sadness": 0.14, "anger": 0.14, "fear": 0.14,
        "surprise": 0.14, "love": 0.14, "anxiety": 0.14
    })
    wobble_offsets: List[float] = field(default_factory=lambda: [0.0] * 7)
    primary_color: str = "#d8d3f5"
    stroke_color: str = "#eaff8a"
    smoothing_factor: float = 0.12


@dataclass
class MemoryRecord:
    """Universal memory unit for the 4-tier shared memory architecture."""
    record_id: str
    category: str  # working, episodic, semantic, affective
    key: str
    content: str
    metadata: Dict[str, Any] = field(default_factory=dict)
    author: str = "system"
    tags: List[str] = field(default_factory=list)
    timestamp: float = field(default_factory=time.time)
    sha256: str = ""


@dataclass
class SemanticRelation:
    """Directed edge in the shared semantic knowledge graph."""
    source_concept: str
    target_concept: str
    relation: str = "relates_to"
    weight: float = 1.0


@dataclass
class SharedMemoryComponent(Component):
    """
    Unified 4-Tier Shared Memory Architecture for multi-agent councils:
    1. Working Memory (Blackboard / Scratchpad / Consensus locks)
    2. Episodic Memory (Chronological hash-chained event timeline)
    3. Semantic Memory (Concept graph, associative Hebbian links, ontology)
    4. Affective Memory (Obsidian frontmatter notes & somatic coping states)
    """
    BITMASK = MASK_SHARED_MEMORY
    # Working Blackboard: topic -> List[proposals/notes]
    working_blackboard: Dict[str, List[Dict[str, Any]]] = field(default_factory=dict)
    # Episodic Ledger: list of chronological records
    episodic_ledger: List[MemoryRecord] = field(default_factory=list)
    # Semantic Graph: concept -> properties and concept relations
    semantic_concepts: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    semantic_relations: List[SemanticRelation] = field(default_factory=list)
    # Affective Memory: emotion logs, grounding milestones, stress anchors
    affective_vault: List[Dict[str, Any]] = field(default_factory=list)
    # Fast Inverted Index: token -> Set[record_id]
    inverted_index: Dict[str, Set[str]] = field(default_factory=dict)
    # Memory Record Lookup: record_id -> MemoryRecord
    records_by_id: Dict[str, MemoryRecord] = field(default_factory=dict)


@dataclass
class HarvestedArticle:
    url_or_id: str
    title: str
    source_type: str  # web, news_rss, book, video_transcript, picture_meta, entertainment
    content: str
    author: str = ""
    summary: str = ""
    tags: List[str] = field(default_factory=list)
    timestamp: float = field(default_factory=time.time)


@dataclass
class ContentHarvesterComponent(Component):
    """Stores harvested external content: web articles, news feeds, book chapters, media metadata."""
    BITMASK = MASK_CONTENT_HARVESTER
    articles: List[HarvestedArticle] = field(default_factory=list)
    feed_sources: List[Dict[str, str]] = field(default_factory=list)
    books: Dict[str, List[Dict[str, Any]]] = field(default_factory=dict)
    media_catalog: List[Dict[str, Any]] = field(default_factory=list)


@dataclass
class MediaCreationComponent(Component):
    """Manages procedural generation of faceless cinema storyboards, audio specs, and 3D scenes."""
    BITMASK = MASK_MEDIA_CREATION
    storyboards: List[Dict[str, Any]] = field(default_factory=list)
    audio_specs: List[Dict[str, Any]] = field(default_factory=list)
    image_prompts: List[Dict[str, Any]] = field(default_factory=list)
    scene_3d_specs: List[Dict[str, Any]] = field(default_factory=list)


@dataclass
class SoftwareHardwareSpecComponent(Component):
    """Stores generated specifications for sites, software architectures, and hardware/IoT/BOMs."""
    BITMASK = MASK_HARDWARE_SPEC
    site_scaffolds: List[Dict[str, Any]] = field(default_factory=list)
    software_specs: List[Dict[str, Any]] = field(default_factory=list)
    hardware_specs: List[Dict[str, Any]] = field(default_factory=list)
    firmware_sketches: List[Dict[str, Any]] = field(default_factory=list)


@dataclass
class WorldClassCreativeComponent(Component):
    """Stores vector assets, design tokens, multitrack video/audio sequences, and 3D PBR scene graphs."""
    BITMASK = MASK_WORLD_CLASS_CREATIVE
    vector_assets: List[Dict[str, Any]] = field(default_factory=list)
    design_token_sets: List[Dict[str, Any]] = field(default_factory=list)
    multitrack_timelines: List[Dict[str, Any]] = field(default_factory=list)
    pbr_scene_graphs: List[Dict[str, Any]] = field(default_factory=list)


@dataclass
class WorldClassAiAppComponent(Component):
    """Stores in-app AI editing sessions, unified surgical diffs, AST symbol tables, and live preview bridges."""
    BITMASK = MASK_WORLD_CLASS_AI_APP
    diff_patches: List[Dict[str, Any]] = field(default_factory=list)
    symbol_tables: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    live_preview_bridges: List[Dict[str, Any]] = field(default_factory=list)
    editing_sessions: Dict[str, List[Dict[str, Any]]] = field(default_factory=dict)


@dataclass
class WorldClassDevOpsComponent(Component):
    """Stores containerization manifests, CI/CD matrices, OpenAPI specs, and DB migration scripts."""
    BITMASK = MASK_WORLD_CLASS_DEV_OPS
    dockerfiles: List[Dict[str, Any]] = field(default_factory=list)
    cicd_workflows: List[Dict[str, Any]] = field(default_factory=list)
    openapi_specs: List[Dict[str, Any]] = field(default_factory=list)
    db_schemas_and_migrations: List[Dict[str, Any]] = field(default_factory=list)


@dataclass
class WorldClassPublishingComponent(Component):
    """Stores published articles, multi-format feeds (RSS/JSON), SSG deployment configs, and newsletter templates."""
    BITMASK = MASK_WORLD_CLASS_PUBLISHING
    published_posts: List[Dict[str, Any]] = field(default_factory=list)
    rss_feeds: List[Dict[str, Any]] = field(default_factory=list)
    deployment_bundles: List[Dict[str, Any]] = field(default_factory=list)
    newsletter_templates: List[Dict[str, Any]] = field(default_factory=list)


@dataclass
class WorldClassCommerceComponent(Component):
    """Stores product SKUs, checkout specs, cryptographically signed invoices, and licensing records."""
    BITMASK = MASK_WORLD_CLASS_COMMERCE
    product_catalog: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    checkout_contracts: List[Dict[str, Any]] = field(default_factory=list)
    invoices: List[Dict[str, Any]] = field(default_factory=list)
    license_tokens: List[Dict[str, Any]] = field(default_factory=list)
    pricing_matrices: List[Dict[str, Any]] = field(default_factory=list)


@dataclass
class WorldClassTelemetryComponent(Component):
    """Stores zero-cloud events, exception stack traces, latency benchmarks, funnels, and cohorts."""
    BITMASK = MASK_WORLD_CLASS_TELEMETRY
    events: List[Dict[str, Any]] = field(default_factory=list)
    exceptions: List[Dict[str, Any]] = field(default_factory=list)
    performance_benchmarks: List[Dict[str, Any]] = field(default_factory=list)
    funnel_reports: List[Dict[str, Any]] = field(default_factory=list)
    retention_cohorts: List[Dict[str, Any]] = field(default_factory=list)


@dataclass
class WorldClassTrendsComponent(Component):
    """Stores keyword velocity metrics, emergence anomalies, momentum scores, and radar reports."""
    BITMASK = MASK_WORLD_CLASS_TRENDS
    signals: Dict[str, List[Dict[str, Any]]] = field(default_factory=dict)
    velocity_metrics: Dict[str, Dict[str, float]] = field(default_factory=dict)
    lifecycle_states: Dict[str, str] = field(default_factory=dict)
    trend_reports: List[Dict[str, Any]] = field(default_factory=list)


@dataclass
class WorldClassTriggersComponent(Component):
    """Stores reactive triggers (cron, webhook, metric), action cascades, and execution audit logs."""
    BITMASK = MASK_WORLD_CLASS_TRIGGERS
    registered_triggers: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    action_cascades: Dict[str, List[Dict[str, Any]]] = field(default_factory=dict)
    execution_audit_log: List[Dict[str, Any]] = field(default_factory=list)


@dataclass
class WorldClassPitchesComponent(Component):
    """Stores 10-slide pitch decks, interactive HTML5 presentations, executive 1-pagers, and TAM calculations."""
    BITMASK = MASK_WORLD_CLASS_PITCHES
    pitch_decks: List[Dict[str, Any]] = field(default_factory=list)
    executive_one_pagers: List[Dict[str, Any]] = field(default_factory=list)
    elevator_pitches: List[Dict[str, Any]] = field(default_factory=list)
    market_sizings: List[Dict[str, Any]] = field(default_factory=list)


@dataclass
class UserPersonaComponent(Component):
    """Stores demographic, psychographic, workflow task, and critique data for user personas (ages 17-47)."""
    BITMASK = MASK_USER_PERSONA
    persona_id: str
    name: str
    age: int
    generation: str  # Gen Z, Zillennial, Millennial, Gen X
    role: str
    primary_goal: str  # post, play, use, sell, fix, email, pitch, ad, automate, audit
    test_scenario: str
    expectations: List[str] = field(default_factory=list)
    friction_points: List[str] = field(default_factory=list)
    aesthetic_preference: str = ""
    satisfaction_score: float = 0.0  # 0.0 to 10.0
    created_artifacts: List[Dict[str, Any]] = field(default_factory=list)
    feedback_notes: List[str] = field(default_factory=list)
    incorporated_suggestions: List[str] = field(default_factory=list)
    resolved_frictions: List[str] = field(default_factory=list)
    remeasurement_score: float = 0.0  # 0.0 to 10.0
    remeasurement_notes: List[str] = field(default_factory=list)


@dataclass
class AestheticCultureComponent(Component):
    """Stores aesthetic benchmarking, typography pairings, color harmonies, and curve evaluation metrics."""
    BITMASK = MASK_AESTHETIC_CULTURE
    active_theme: str = "Obsidian Cyber-Anime"
    color_palette: Dict[str, str] = field(default_factory=dict)
    typography_scale: Dict[str, str] = field(default_factory=dict)
    anime_references: List[str] = field(default_factory=list)
    shorts_references: List[str] = field(default_factory=list)
    ad_references: List[str] = field(default_factory=list)
    commercial_references: List[str] = field(default_factory=list)
    curve_rating: float = 0.0  # 0.0 to 10.0
    curve_audit: Dict[str, Any] = field(default_factory=dict)


@dataclass
class CinemaStudioDirectorComponent(Component):
    """
    Manages DaVinci-grade cinematic director dock, camera motion vectors, Kelvin film looks,
    Seedance/Wan prompt compilers, and episodic streaming showcase.
    """
    BITMASK = MASK_CINEMA_STUDIO
    director_mode: str = "cinema"  # cinema, marketing, fashion
    active_engine: str = "seedance_2.0_fast"  # seedance_2.0_fast, wan_2.1_offline
    active_projects: List[Dict[str, Any]] = field(default_factory=list)
    camera_vectors: List[Dict[str, Any]] = field(default_factory=list)
    film_looks: List[Dict[str, Any]] = field(default_factory=list)
    motion_prompts: List[Dict[str, Any]] = field(default_factory=list)
    episodic_showcase: List[Dict[str, Any]] = field(default_factory=list)


@dataclass
class MultiReferenceLockerComponent(Component):
    """
    Manages OpenArt-grade 14-slot visual reference matrix for character face/hair/costume consistency,
    world/lighting persistence, and style embeddings (steampunk anime, ink cross-hatch, halftone comic).
    """
    BITMASK = MASK_MULTI_REFERENCE_LOCK
    max_slots: int = 14
    allocated_slots: List[Dict[str, Any]] = field(default_factory=list)
    character_locks: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    world_locks: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    style_embeddings: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    deterministic_seed: int = 42
    negative_prompts: List[str] = field(default_factory=lambda: [
        "blurry", "deformed face", "extra limbs", "temporal flicker",
        "jpeg artifacts", "overexposed", "plastic skin", "mutated hands"
    ])


@dataclass
class Spatial3DPrintComponent(Component):
    """
    Manages Tripo3D-grade mesh topology inspection (faces, vertices, edges), PBR shading preview spheres
    (clay, obsidian, metallic, gold, iridescent, wireframe), 3D print check validation, and offline turntable viewers.
    """
    BITMASK = MASK_SPATIAL_3D_PRINT
    inspected_meshes: List[Dict[str, Any]] = field(default_factory=list)
    shading_passes: List[Dict[str, Any]] = field(default_factory=list)
    printability_audits: List[Dict[str, Any]] = field(default_factory=list)
    offline_turntables: List[Dict[str, Any]] = field(default_factory=list)





