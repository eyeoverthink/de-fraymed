"""
DE-FRAYMED Local Model Context Protocol (MCP) Server
Implements an offline-first JSON-RPC / Stdio MCP tool server for local agent clients:
- Memory: mcp_memory_store, mcp_memory_search, mcp_memory_blackboard
- Ingestion: mcp_content_ingest, mcp_feed_read, mcp_book_query
- Creation: mcp_scaffold_site, mcp_scaffold_software, mcp_spec_hardware, mcp_media_generate
- Coping: mcp_affective_cope (somatic de-escalation & grounding)
- Council: mcp_council_deliberate (multi-persona debate & gap analysis)
"""

import json
import sys
import time
from typing import Dict, List, Any, Optional
from .core import EntityManager, Entity
from .components import (
    SharedMemoryComponent,
    ContentHarvesterComponent,
    MediaCreationComponent,
    SoftwareHardwareSpecComponent,
    MicroEmotionComponent,
    EmpatheticGroundingComponent,
    IdentityComponent,
    PsychologicalComponent,
    TraitVectorComponent,
)
from .shared_memory import SharedMemorySystem
from .content_tools import UniversalContentSystem, UniversalCreationSystem
from .systems import (
    MicroEmotionalDetectionSystem,
    EmpatheticContinuitySystem,
    CouncilDeliberationSystem,
)


class LocalMcpServer:
    """Local offline Model Context Protocol server exposing tool endpoints."""

    def __init__(self, em: Optional[EntityManager] = None):
        self.em = em or EntityManager()
        self.root_entity = self.em.create_entity("mcp_hub_root")

        # Attach core operational components
        self.em.add_component(self.root_entity, SharedMemoryComponent())
        self.em.add_component(self.root_entity, ContentHarvesterComponent())
        self.em.add_component(self.root_entity, MediaCreationComponent())
        self.em.add_component(self.root_entity, SoftwareHardwareSpecComponent())
        self.em.add_component(self.root_entity, MicroEmotionComponent())
        self.em.add_component(self.root_entity, EmpatheticGroundingComponent())

        # Instantiate systems
        self.shared_mem_system = SharedMemorySystem()
        self.content_system = UniversalContentSystem()
        self.creation_system = UniversalCreationSystem()
        self.emotion_system = MicroEmotionalDetectionSystem()
        self.empathy_system = EmpatheticContinuitySystem()
        self.council_system = CouncilDeliberationSystem()

    def list_tools(self) -> List[Dict[str, Any]]:
        """Returns MCP tool definitions formatted for Claude, Cursor, and VS Code."""
        return [
            {
                "name": "defraymed_memory_store",
                "description": "Store a record into working, episodic, semantic, or affective memory tiers.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "category": {"type": "string", "enum": ["working", "episodic", "semantic", "affective"]},
                        "key": {"type": "string", "description": "Unique key or topic"},
                        "content": {"type": "string", "description": "Text payload"},
                        "tags": {"type": "array", "items": {"type": "string"}},
                    },
                    "required": ["category", "key", "content"],
                },
            },
            {
                "name": "defraymed_memory_search",
                "description": "Search shared memory using fast local BM25/Jaccard ranking without cloud APIs.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "query": {"type": "string", "description": "Search query"},
                        "category": {"type": "string", "enum": ["working", "episodic", "semantic", "affective"]},
                        "top_k": {"type": "integer", "default": 5},
                    },
                    "required": ["query"],
                },
            },
            {
                "name": "defraymed_memory_blackboard",
                "description": "Post or read from the multi-agent working blackboard.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "action": {"type": "string", "enum": ["read", "post"]},
                        "topic": {"type": "string"},
                        "proposal": {"type": "string"},
                        "author": {"type": "string", "default": "agent"},
                    },
                    "required": ["action"],
                },
            },
            {
                "name": "defraymed_content_ingest",
                "description": "Ingest web article, news feed, book chapter, or media metadata into memory.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "source_type": {"type": "string", "enum": ["web", "news_rss", "book", "video_transcript", "picture_meta"]},
                        "title": {"type": "string"},
                        "content": {"type": "string"},
                        "url_or_id": {"type": "string"},
                        "tags": {"type": "array", "items": {"type": "string"}},
                    },
                    "required": ["source_type", "title", "content"],
                },
            },
            {
                "name": "defraymed_scaffold_site",
                "description": "Generate a responsive HTML5/CSS Grid site scaffold with dark/light spatial glass theme.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "site_name": {"type": "string"},
                        "theme": {"type": "string", "default": "spatial-glass-kelvin"},
                        "pages": {"type": "array", "items": {"type": "string"}},
                    },
                    "required": ["site_name"],
                },
            },
            {
                "name": "defraymed_scaffold_software",
                "description": "Generate modular software architecture with CLI entrypoint, API routes, and test harness.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "project_name": {"type": "string"},
                        "language": {"type": "string", "default": "python"},
                        "endpoints": {"type": "array", "items": {"type": "string"}},
                    },
                    "required": ["project_name"],
                },
            },
            {
                "name": "defraymed_spec_hardware",
                "description": "Generate MCU pinouts, Bill of Materials (BOM), wirelists, and C++ firmware.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "device_name": {"type": "string"},
                        "target_mcu": {"type": "string", "default": "ESP32-S3"},
                        "sensors": {"type": "array", "items": {"type": "string"}},
                        "actuators": {"type": "array", "items": {"type": "string"}},
                    },
                    "required": ["device_name"],
                },
            },
            {
                "name": "defraymed_media_generate",
                "description": "Generate faceless cinema storyboard with camera rigs, keyframe cues, and -18dB audio ducking.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "title": {"type": "string"},
                        "duration_sec": {"type": "integer", "default": 120},
                        "hosts": {"type": "array", "items": {"type": "string"}},
                    },
                    "required": ["title"],
                },
            },
            {
                "name": "defraymed_affective_cope",
                "description": "Detect micro-emotions and invoke somatic de-escalation protocols (box breathing, 5-4-3-2-1, cognitive rewind, somatic reset).",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "text": {"type": "string", "description": "User or agent input text to evaluate for emotional distress"},
                    },
                    "required": ["text"],
                },
            },
            {
                "name": "defraymed_council_deliberate",
                "description": "Execute multi-persona Master Design Council deliberation over UX/UI, LLM/AI, and media gaps.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "topic": {"type": "string", "description": "Design topic or gap analysis request"},
                    },
                    "required": ["topic"],
                },
            },
        ]

    def call_tool(self, name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
        """Dispatches tool execution locally and returns structured results with SHA-256 receipts."""
        try:
            if name == "defraymed_memory_store":
                rec = self.shared_mem_system.store(
                    em=self.em,
                    entity=self.root_entity,
                    category=arguments["category"],
                    key=arguments["key"],
                    content=arguments["content"],
                    tags=arguments.get("tags", []),
                    author=arguments.get("author", "mcp_client"),
                )
                return {"success": True, "record_id": rec.record_id, "sha256": rec.sha256}

            elif name == "defraymed_memory_search":
                results = self.shared_mem_system.search(
                    em=self.em,
                    entity=self.root_entity,
                    query=arguments["query"],
                    category=arguments.get("category"),
                    top_k=arguments.get("top_k", 5),
                )
                return {"success": True, "results": results, "count": len(results)}

            elif name == "defraymed_memory_blackboard":
                action = arguments.get("action", "read")
                if action == "post":
                    rec = self.shared_mem_system.post_blackboard(
                        em=self.em,
                        entity=self.root_entity,
                        topic=arguments.get("topic", "general"),
                        proposal=arguments.get("proposal", ""),
                        author=arguments.get("author", "mcp_client"),
                    )
                    return {"success": True, "posted": True, "record_id": rec.record_id}
                else:
                    bb = self.shared_mem_system.read_blackboard(
                        em=self.em,
                        entity=self.root_entity,
                        topic=arguments.get("topic"),
                    )
                    return {"success": True, "blackboard": bb}

            elif name == "defraymed_content_ingest":
                art = self.content_system.ingest_article(
                    em=self.em,
                    entity=self.root_entity,
                    url_or_id=arguments.get("url_or_id", "local://ingest"),
                    title=arguments["title"],
                    content=arguments["content"],
                    source_type=arguments.get("source_type", "web"),
                    tags=arguments.get("tags", []),
                    shared_mem_system=self.shared_mem_system,
                )
                return {"success": True, "title": art.title, "summary": art.summary, "source_type": art.source_type}

            elif name == "defraymed_scaffold_site":
                scaffold = self.creation_system.scaffold_site(
                    em=self.em,
                    entity=self.root_entity,
                    site_name=arguments["site_name"],
                    theme=arguments.get("theme", "spatial-glass-kelvin"),
                    pages=arguments.get("pages"),
                )
                return {"success": True, "site_name": scaffold["site_name"], "sha256": scaffold["sha256"], "code_snippet": scaffold["html_code"][:300] + "..."}

            elif name == "defraymed_scaffold_software":
                sw = self.creation_system.scaffold_software(
                    em=self.em,
                    entity=self.root_entity,
                    project_name=arguments["project_name"],
                    language=arguments.get("language", "python"),
                    endpoints=arguments.get("endpoints"),
                )
                return {"success": True, "project_name": sw["project_name"], "files": list(sw["files"].keys()), "sha256": sw["sha256"]}

            elif name == "defraymed_spec_hardware":
                hw = self.creation_system.spec_hardware(
                    em=self.em,
                    entity=self.root_entity,
                    device_name=arguments["device_name"],
                    target_mcu=arguments.get("target_mcu", "ESP32-S3"),
                    sensors=arguments.get("sensors"),
                    actuators=arguments.get("actuators"),
                )
                return {
                    "success": True,
                    "device_name": hw["device_name"],
                    "target_mcu": hw["target_mcu"],
                    "total_bom_cost_usd": hw["total_bom_cost_usd"],
                    "pinout_count": len(hw["pinout_map"]),
                    "sha256": hw["sha256"],
                }

            elif name == "defraymed_media_generate":
                sb = self.creation_system.create_media_storyboard(
                    em=self.em,
                    entity=self.root_entity,
                    title=arguments["title"],
                    duration_sec=arguments.get("duration_sec", 120),
                    hosts=arguments.get("hosts"),
                )
                return {"success": True, "title": sb["title"], "shot_count": len(sb["shots"]), "sha256": sb["sha256"]}

            elif name == "defraymed_affective_cope":
                text = arguments.get("text", "")
                self.emotion_system.detect(self.em, self.root_entity, text)
                resp = self.empathy_system.generate_response(self.em, self.root_entity, text)
                return {
                    "success": True,
                    "coping_response": resp["response"],
                    "grounding_triggered": resp["grounding_triggered"],
                    "technique": resp["technique"],
                    "continuity_thread": resp["continuity_thread"],
                }

            elif name == "defraymed_council_deliberate":
                topic = arguments.get("topic", "System Architecture Analysis")
                # Query entities having identity and traits
                council_entities = self.em.query(IdentityComponent.BITMASK | TraitVectorComponent.BITMASK)
                if not council_entities:
                    # Provide root entity with fallback traits
                    council_entities = [self.root_entity]
                    self.em.add_component(self.root_entity, IdentityComponent(name="Master Architect", slug="master-architect", archetype="Architect"))
                    self.em.add_component(self.root_entity, PsychologicalComponent(genius="System Design", voice="precise", hook="Decapped die", secret="none", leak="none", contradiction="none"))
                    self.em.add_component(self.root_entity, TraitVectorComponent())

                res = self.council_system.deliberate(self.em, council_entities, topic)
                return {"success": True, "deliberation": res}

            else:
                return {"error": f"Unknown tool: {name}"}

        except Exception as e:
            return {"error": str(e)}
