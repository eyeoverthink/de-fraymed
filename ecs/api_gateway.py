"""
DE-FRAYMED Sovereign API Gateway
Unified local-first API router managing $0.00 compute endpoints:
- Ollama local model bindings & deterministic failover
- REST/JSON-RPC endpoints for Memory, Ingestion, Creation, Coping, and Council
- Zero-cloud AST-sandboxed tool broker
"""

import json
import time
from typing import Dict, List, Any, Optional
from .core import EntityManager, Entity
from .components import (
    IdentityComponent,
    PsychologicalComponent,
    TraitVectorComponent,
    SharedMemoryComponent,
    ContentHarvesterComponent,
    MediaCreationComponent,
    SoftwareHardwareSpecComponent,
    MicroEmotionComponent,
    EmpatheticGroundingComponent,
    WorldClassCreativeComponent,
    WorldClassAiAppComponent,
    WorldClassDevOpsComponent,
    WorldClassPublishingComponent,
    WorldClassCommerceComponent,
    WorldClassTelemetryComponent,
    WorldClassTrendsComponent,
    WorldClassTriggersComponent,
    WorldClassPitchesComponent,
)
from .shared_memory import SharedMemorySystem
from .content_tools import UniversalContentSystem, UniversalCreationSystem
from .systems import (
    MicroEmotionalDetectionSystem,
    EmpatheticContinuitySystem,
    CouncilDeliberationSystem,
    IntentRouterSystem,
)
from .world_class_engines import (
    CreativeToolsEngine,
    AiInAppEngine,
    AgenticSoftwareEngine,
    DevToolsEngine,
    PublishingEngine,
    CommerceEngine,
    TrackingTelemetryEngine,
    TrendsEngine,
    TriggersAutomationEngine,
    PitchesEngine,
)
from .world_class_council import WorldClassCouncilSystem
from .user_personas import (
    UserPersonaSimulationSystem,
    CulturalAestheticBenchmark,
    ADAPTIVE_DESIGN_THEMES,
    export_theme_css,
)


class SovereignApiGateway:
    """Local offline API Gateway providing unified access to DE-FRAYMED capabilities."""

    def __init__(self, em: Optional[EntityManager] = None):
        self.em = em or EntityManager()
        self.gateway_entity = self.em.create_entity("api_gateway_root")

        # Attach necessary data components
        self.em.add_component(self.gateway_entity, SharedMemoryComponent())
        self.em.add_component(self.gateway_entity, ContentHarvesterComponent())
        self.em.add_component(self.gateway_entity, MediaCreationComponent())
        self.em.add_component(self.gateway_entity, SoftwareHardwareSpecComponent())
        self.em.add_component(self.gateway_entity, MicroEmotionComponent())
        self.em.add_component(self.gateway_entity, EmpatheticGroundingComponent())
        self.em.add_component(self.gateway_entity, WorldClassCreativeComponent())
        self.em.add_component(self.gateway_entity, WorldClassAiAppComponent())
        self.em.add_component(self.gateway_entity, WorldClassDevOpsComponent())
        self.em.add_component(self.gateway_entity, WorldClassPublishingComponent())
        self.em.add_component(self.gateway_entity, WorldClassCommerceComponent())
        self.em.add_component(self.gateway_entity, WorldClassTelemetryComponent())
        self.em.add_component(self.gateway_entity, WorldClassTrendsComponent())
        self.em.add_component(self.gateway_entity, WorldClassTriggersComponent())
        self.em.add_component(self.gateway_entity, WorldClassPitchesComponent())

        # Instantiate systems
        self.intent_router = IntentRouterSystem()
        self.shared_mem = SharedMemorySystem()
        self.content_sys = UniversalContentSystem()
        self.creation_sys = UniversalCreationSystem()
        self.emotion_sys = MicroEmotionalDetectionSystem()
        self.empathy_sys = EmpatheticContinuitySystem()
        self.council_sys = CouncilDeliberationSystem()
        self.creative_engine = CreativeToolsEngine()
        self.ai_app_engine = AiInAppEngine()
        self.agentic_engine = AgenticSoftwareEngine()
        self.dev_tools_engine = DevToolsEngine()
        self.publishing_engine = PublishingEngine()
        self.commerce_engine = CommerceEngine()
        self.telemetry_engine = TrackingTelemetryEngine()
        self.trends_engine = TrendsEngine()
        self.triggers_engine = TriggersAutomationEngine()
        self.pitches_engine = PitchesEngine()
        self.benchmark_council = WorldClassCouncilSystem(self.em)
        self.persona_sim_system = UserPersonaSimulationSystem(self.em)
        self.cultural_benchmark = CulturalAestheticBenchmark()

    def handle_request(self, endpoint: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Dispatches incoming API payload to appropriate offline engine."""
        ep = endpoint.strip("/").lower()

        if ep in ["health", "status"]:
            return {
                "status": "ONLINE",
                "compute_cost": "$0.00 / sec",
                "mode": "Sovereign Offline / Project Nomad Local",
                "timestamp": time.time(),
                "endpoints": [
                    "/api/health",
                    "/api/route",
                    "/api/memory/store",
                    "/api/memory/search",
                    "/api/memory/blackboard",
                    "/api/content/ingest",
                    "/api/create/site",
                    "/api/create/software",
                    "/api/create/hardware",
                    "/api/create/media",
                    "/api/cope/grounding",
                    "/api/council/deliberate",
                    "/api/world_class/benchmark_audit",
                    "/api/personas/simulate",
                    "/api/personas/remeasure",
                    "/api/personas/audit",
                    "/api/personas/theme",
                ],
            }

        elif ep == "route":
            prompt = payload.get("prompt", "")
            return self.intent_router.route_intent(prompt)

        elif ep == "memory/store":
            rec = self.shared_mem.store(
                em=self.em,
                entity=self.gateway_entity,
                category=payload.get("category", "episodic"),
                key=payload.get("key", "default_key"),
                content=payload.get("content", ""),
                metadata=payload.get("metadata"),
                author=payload.get("author", "api_client"),
                tags=payload.get("tags"),
            )
            return {"success": True, "record_id": rec.record_id, "sha256": rec.sha256}

        elif ep == "memory/search":
            results = self.shared_mem.search(
                em=self.em,
                entity=self.gateway_entity,
                query=payload.get("query", ""),
                category=payload.get("category"),
                top_k=payload.get("top_k", 5),
            )
            return {"success": True, "results": results, "count": len(results)}

        elif ep == "memory/blackboard":
            action = payload.get("action", "read")
            if action == "post":
                rec = self.shared_mem.post_blackboard(
                    em=self.em,
                    entity=self.gateway_entity,
                    topic=payload.get("topic", "general"),
                    proposal=payload.get("proposal", ""),
                    author=payload.get("author", "api_client"),
                )
                return {"success": True, "posted": True, "record_id": rec.record_id}
            else:
                bb = self.shared_mem.read_blackboard(
                    em=self.em,
                    entity=self.gateway_entity,
                    topic=payload.get("topic"),
                )
                return {"success": True, "blackboard": bb}

        elif ep == "content/ingest":
            art = self.content_sys.ingest_article(
                em=self.em,
                entity=self.gateway_entity,
                url_or_id=payload.get("url_or_id", "api://ingest"),
                title=payload.get("title", "Untitled Document"),
                content=payload.get("content", ""),
                source_type=payload.get("source_type", "web"),
                tags=payload.get("tags"),
                shared_mem_system=self.shared_mem,
            )
            return {"success": True, "title": art.title, "source_type": art.source_type, "summary": art.summary}

        elif ep == "create/site":
            scaffold = self.creation_sys.scaffold_site(
                em=self.em,
                entity=self.gateway_entity,
                site_name=payload.get("site_name", "Nomad Portal"),
                theme=payload.get("theme", "spatial-glass-kelvin"),
                pages=payload.get("pages"),
            )
            return {"success": True, "site": scaffold}

        elif ep == "create/software":
            sw = self.creation_sys.scaffold_software(
                em=self.em,
                entity=self.gateway_entity,
                project_name=payload.get("project_name", "nomad_app"),
                language=payload.get("language", "python"),
                endpoints=payload.get("endpoints"),
            )
            return {"success": True, "software": sw}

        elif ep == "create/hardware":
            hw = self.creation_sys.spec_hardware(
                em=self.em,
                entity=self.gateway_entity,
                device_name=payload.get("device_name", "Nomad Sensor Node"),
                target_mcu=payload.get("target_mcu", "ESP32-S3"),
                sensors=payload.get("sensors"),
                actuators=payload.get("actuators"),
            )
            return {"success": True, "hardware": hw}

        elif ep == "create/media":
            sb = self.creation_sys.create_media_storyboard(
                em=self.em,
                entity=self.gateway_entity,
                title=payload.get("title", "Nomad Field Log"),
                duration_sec=payload.get("duration_sec", 120),
                hosts=payload.get("hosts"),
            )
            return {"success": True, "storyboard": sb}

        elif ep == "cope/grounding":
            text = payload.get("text", "")
            self.emotion_sys.detect(self.em, self.gateway_entity, text)
            res = self.empathy_sys.generate_response(self.em, self.gateway_entity, text)
            return {"success": True, "grounding": res}

        elif ep == "council/deliberate":
            topic = payload.get("topic", "System Gap Analysis")
            council_entities = self.em.query(IdentityComponent.BITMASK | TraitVectorComponent.BITMASK)
            if not council_entities:
                council_entities = [self.gateway_entity]
                self.em.add_component(self.gateway_entity, IdentityComponent(name="Master Architect", slug="master-architect", archetype="Architect"))
                self.em.add_component(self.gateway_entity, PsychologicalComponent(genius="System Architecture", voice="precise", hook="Decapped die", secret="none", leak="none", contradiction="none"))
                self.em.add_component(self.gateway_entity, TraitVectorComponent())

            delib = self.council_sys.deliberate(self.em, council_entities, topic)
            return {"success": True, "deliberation": delib}

        elif ep == "world_class/creative":
            svg = self.creative_engine.generate_vector_svg(self.em, self.gateway_entity, payload.get("shape_type", "radar_chart"), title=payload.get("title", "Vector Asset"))
            tokens = self.creative_engine.generate_design_tokens(self.em, self.gateway_entity)
            return {"success": True, "svg": svg, "tokens": tokens}

        elif ep == "world_class/ai_app":
            diff = self.ai_app_engine.generate_inline_diff(self.em, self.gateway_entity, payload.get("file_path", "app.py"), payload.get("original", ""), payload.get("modified", ""))
            return {"success": True, "diff": diff}

        elif ep == "world_class/agentic":
            loop = self.agentic_engine.execute_agentic_loop(payload.get("task", "task"), payload.get("context_files", {}), max_iterations=payload.get("max_iterations", 4))
            return {"success": True, "agentic_loop": loop}

        elif ep == "world_class/dev_tools":
            docker = self.dev_tools_engine.generate_dockerfile(self.em, self.gateway_entity, language=payload.get("language", "python"))
            ci = self.dev_tools_engine.generate_github_actions_ci(self.em, self.gateway_entity, repo_name=payload.get("repo_name", "app"))
            return {"success": True, "dockerfile": docker, "ci_workflow": ci}

        elif ep == "world_class/publishing":
            post = self.publishing_engine.publish_post(self.em, self.gateway_entity, title=payload.get("title", "Post"), slug=payload.get("slug", "post"), markdown_body=payload.get("markdown", ""))
            return {"success": True, "post": post}

        elif ep == "world_class/commerce":
            inv = self.commerce_engine.generate_invoice(self.em, self.gateway_entity, invoice_number=payload.get("invoice_number", "INV-001"), customer_name=payload.get("customer", "Customer"), line_items=payload.get("line_items", [{"desc": "Item", "qty": 1, "price": 50.0}]))
            return {"success": True, "invoice": inv}

        elif ep == "world_class/telemetry":
            ev = self.telemetry_engine.track_event(self.em, self.gateway_entity, event_name=payload.get("event", "action"), distinct_id=payload.get("distinct_id", "anon"))
            return {"success": True, "event": ev}

        elif ep == "world_class/trends":
            rep = self.trends_engine.generate_trend_report(self.em, self.gateway_entity, payload.get("topics", ["ai", "edge"]))
            return {"success": True, "trend_report": rep}

        elif ep == "world_class/triggers":
            res = self.triggers_engine.evaluate_trigger_event(self.em, self.gateway_entity, trigger_id=payload.get("trigger_id", "trig_1"), event_payload=payload.get("payload", {}))
            return {"success": True, "trigger_evaluation": res}

        elif ep == "world_class/pitches":
            deck = self.pitches_engine.generate_pitch_deck(self.em, self.gateway_entity, startup_name=payload.get("startup_name", "Nomad"), one_liner=payload.get("one_liner", "Sovereign AI"), problem=payload.get("problem", "Lock-in"), solution=payload.get("solution", "Edge AI"))
            return {"success": True, "pitch_deck": deck}

        elif ep == "world_class/benchmark_audit":
            audit = self.benchmark_council.run_benchmark_audit()
            return {"success": True, "audit": audit}

        elif ep in ["personas/simulate", "api/personas/simulate"]:
            report = self.persona_sim_system.simulate_all_personas()
            return {"success": True, "cohort_report": report}

        elif ep in ["personas/remeasure", "api/personas/remeasure"]:
            report = self.persona_sim_system.simulate_remeasurement()
            return {"success": True, "remeasurement_report": report}

        elif ep in ["personas/audit", "api/personas/audit", "culture/audit"]:
            audit = self.cultural_benchmark.run_full_cultural_audit()
            return {"success": True, "cultural_audit": audit}

        elif ep in ["personas/theme", "api/personas/theme"]:
            theme_id = payload.get("theme_id", "obsidian_cyber_anime")
            fmt = payload.get("format", "css")
            if theme_id not in ADAPTIVE_DESIGN_THEMES:
                return {"error": f"Unknown theme_id: {theme_id}. Available: {list(ADAPTIVE_DESIGN_THEMES.keys())}"}
            theme_spec = ADAPTIVE_DESIGN_THEMES[theme_id]
            if fmt == "css":
                css = export_theme_css(theme_id)
                return {"success": True, "theme_id": theme_id, "theme_name": theme_spec["name"], "css": css}
            return {"success": True, "theme_id": theme_id, "theme": theme_spec}

        else:
            return {"error": f"Endpoint not recognized: {endpoint}"}
