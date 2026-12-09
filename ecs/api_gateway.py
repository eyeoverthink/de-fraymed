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
)
from .shared_memory import SharedMemorySystem
from .content_tools import UniversalContentSystem, UniversalCreationSystem
from .systems import (
    MicroEmotionalDetectionSystem,
    EmpatheticContinuitySystem,
    CouncilDeliberationSystem,
    IntentRouterSystem,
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

        # Instantiate systems
        self.intent_router = IntentRouterSystem()
        self.shared_mem = SharedMemorySystem()
        self.content_sys = UniversalContentSystem()
        self.creation_sys = UniversalCreationSystem()
        self.emotion_sys = MicroEmotionalDetectionSystem()
        self.empathy_sys = EmpatheticContinuitySystem()
        self.council_sys = CouncilDeliberationSystem()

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

        else:
            return {"error": f"Endpoint not recognized: {endpoint}"}
