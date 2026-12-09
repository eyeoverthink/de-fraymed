# DE-FRAYMED

**Sovereign Entity-Component System (ECS) Architecture for Offline Agentic Agency, Training, Continuity, Tools, and Media Creation**  
*Built in collaboration with Project Nomad for zero-cloud, 100% free/local model operations.*

---

## What is DE-FRAYMED?

**DE-FRAYMED** is an open-source, local-first agentic platform designed to bring autonomous agency, neuromorphic training, continuous provenance, tool execution, and rich media creation to **Project Nomad**. 

It eliminates dependency on proprietary, closed-source cloud APIs by leveraging **Ollama** and free offline models (Hermes 3, TinyLlama, Gemma, DeepSeek) with **$0.00/second runtime compute spend**.

### The Five Core Pillars
1. **Agency:** Intent routing, bicameral reasoning, multi-persona councils, Master Design Council (UX, UI, AI, Media, Tools), affective baseline profiles, and decentralized persistent DID world agents.
2. **Training:** Online Hebbian associative plasticity with emotional intensity modulation, 10-neuropil Drosophila connectome (FlyGNN) with affective neuropil priming, and ternary weight quantization.
3. **Continuity:** 4-Tier Universal Shared Memory Lattice (working blackboard, episodic ledger, semantic knowledge graph, affective Obsidian vault), append-only cognitive event ledgers, and Ed25519/SHA-256 provenance receipts.
4. **Tools:** AST-enforced security sandboxing, local MCP (Model Context Protocol) server hub, universal content ingestion (web, news feeds, books, video transcripts, picture metadata), local API gateway, and integrated REA binary/package reverse engineering.
5. **Media Creation:** Full-stack site scaffolder (HTML5/CSS Grid spatial glass), modular software/API scaffolder, hardware IoT/BOM/ESP32 firmware generator, Three.js 3D PBR worlds, 163-bone/14-speech-shape rigs, deterministic visemes, procedural audio at -14 LUFS, faceless cinema directing, and organic radar wobble geometry.

---

## Master Architecture Documents

- 👉 **[`DE_FRAYMED_REVERSE_ENGINEERING_AND_ECS_ARCHITECTURE.md`](DE_FRAYMED_REVERSE_ENGINEERING_AND_ECS_ARCHITECTURE.md)**: Reverse-engineering analysis of all attached systems, interworking dynamics, and exhaustive technical glossary.
- 👉 **[`docs/MASTER_DESIGN_COUNCIL_AND_GAP_ANALYSIS.md`](docs/MASTER_DESIGN_COUNCIL_AND_GAP_ANALYSIS.md)**: Master Design Council (5 Masters in UX, UI, AI, Media, Tools), gap analysis, 4-tier shared memory architecture, and local MCP server specification.
- 👉 **[`docs/WORLD_CLASS_GAP_CLOSURE_AND_BENCHMARK_REPORT.md`](docs/WORLD_CLASS_GAP_CLOSURE_AND_BENCHMARK_REPORT.md)**: 10-category benchmark certification against top-performing global apps (Figma, Cursor, Devin, Docker, Substack, Stripe, PostHog, Google Trends, Zapier, Y Combinator Decks) with verified **9.63 / 10.0** rating.

---

## Repository Structure

```
de-fraymed/
├── DE_FRAYMED_REVERSE_ENGINEERING_AND_ECS_ARCHITECTURE.md  # Master architectural specification & glossary
├── README.md                                               # Platform overview & quickstart
├── docs/                                                   # In-depth architectural blueprints
│   ├── MASTER_DESIGN_COUNCIL_AND_GAP_ANALYSIS.md           # Master council, gap analysis & MCP guide
│   └── WORLD_CLASS_GAP_CLOSURE_AND_BENCHMARK_REPORT.md     # 10-category world-class benchmark audit (9.63/10)
├── ecs/                                                    # True Entity-Component System implementation
│   ├── __init__.py                                         # Package export (60 core ECS types & engines)
│   ├── core.py                                             # Entity, Component, System base types & registry
│   ├── components.py                                       # Component schemas (Identity, Memory, GNN, Specs)
│   ├── systems.py                                          # Stateless system logic processors
│   ├── micro_emotion_lexicon.py                            # Offline 7-axis affective lexicon & emoji dictionary
│   ├── shared_memory.py                                    # 4-tier shared memory lattice & hybrid search
│   ├── content_tools.py                                    # Universal content ingestion & site/code/hardware generators
│   ├── world_class_engines.py                              # Top 10 domain engines (Creative, AI, Devin, DevOps, etc.)
│   ├── world_class_council.py                              # Automated evaluation & benchmark council (>=9.0/10)
│   ├── mcp_server.py                                       # Local Model Context Protocol (MCP) server (21 tools)
│   ├── api_gateway.py                                      # Sovereign local API gateway ($0.00 compute)
│   ├── test_ecs.py                                         # Core ECS unit test suite (17 tests)
│   └── test_world_class.py                                 # World-class domain & benchmark test suite (13 tests)
├── modelfiles/                                             # Free offline Ollama model definitions
│   ├── Modelfile.hermes3                                   # Studio/Agency build & orchestration agent
│   └── Modelfile.tinyllama                                 # Sovereign persona edge agent
└── personas/                                               # Persona definitions & council teams
    ├── canon_personas.json                                 # 14 personas (9 canon + 5 master design personas)
    └── master_design_council.json                          # Dedicated 5-master design council
```

---

## Quickstart & Local Verification

### 1. Run Complete Unit Test Suite (30 Tests, No Network Required)
```bash
python -m unittest discover -s ecs
```

### 2. Build Offline Ollama Models
Ensure [Ollama](https://ollama.ai) is installed locally:
```bash
# Pull free base models
ollama pull hermes3:latest
ollama pull tinyllama:latest

# Build DE-FRAYMED sovereign models
ollama create defraymed-orchestrator -f modelfiles/Modelfile.hermes3
ollama create defraymed-persona -f modelfiles/Modelfile.tinyllama
```

---

## License & Attribution
- **Architect / Owner:** Vaughn D. Scott / EYEOVERTHINK® (US Reg #6098807)
- **License:** Apache License 2.0
