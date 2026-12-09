# DE-FRAYMED

**Sovereign Entity-Component System (ECS) Architecture for Offline Agentic Agency, Training, Continuity, Tools, and Media Creation**  
*Built in collaboration with Project Nomad for zero-cloud, 100% free/local model operations.*

---

## What is DE-FRAYMED?

**DE-FRAYMED** is an open-source, local-first agentic platform designed to bring autonomous agency, neuromorphic training, continuous provenance, tool execution, and rich media creation to **Project Nomad**. 

It eliminates dependency on proprietary, closed-source cloud APIs by leveraging **Ollama** and free offline models (Hermes 3, TinyLlama, Gemma, DeepSeek) with **$0.00/second runtime compute spend**.

### The Five Core Pillars
1. **Agency:** Intent routing, bicameral reasoning, multi-persona councils, and decentralized persistent DID world agents.
2. **Training:** Online Hebbian associative plasticity, 10-neuropil Drosophila connectome (FlyGNN), and ternary weight quantization.
3. **Continuity:** File-first disk memory, append-only cognitive event ledgers, and Ed25519/SHA-256 provenance receipts.
4. **Tools:** AST-enforced security sandboxing, local MCP (Model Context Protocol) servers, and integrated REA binary/package reverse engineering.
5. **Media Creation:** Strict Studio vs. Agency decoupling, Three.js 3D PBR worlds, 163-bone/14-speech-shape rigs, deterministic visemes, procedural audio at -14 LUFS, and faceless cinema directing.

---

## Master Architecture Document

For the comprehensive technical specification, mathematical algorithms, interworking matrices, and exhaustive technical glossary, read:

👉 **[`DE_FRAYMED_REVERSE_ENGINEERING_AND_ECS_ARCHITECTURE.md`](DE_FRAYMED_REVERSE_ENGINEERING_AND_ECS_ARCHITECTURE.md)**

This document details:
- Complete reverse-engineering breakdown of `ULTIMATE_AGENT_ARCHITECTURE.md`, `Learning+Agent+Dynamic+Not.tar.gz`, `Verbal+Kit+Hermes+Modelfile.tar.gz`, `Fraymus+Persona+Forge.tar.gz`, and `rea-main.zip`.
- Interworking dynamics between all core systems.
- Categorized glossary of all functions, methods, modules, libraries, and algorithms.
- Entity-Component System (ECS) data schemas and system processors.

---

## Repository Structure

```
de-fraymed/
├── DE_FRAYMED_REVERSE_ENGINEERING_AND_ECS_ARCHITECTURE.md  # Master architectural specification & glossary
├── README.md                                               # Platform overview & quickstart
├── ecs/                                                    # True Entity-Component System implementation
│   ├── __init__.py                                         # Package export
│   ├── core.py                                             # Entity, Component, System base types & registry
│   ├── components.py                                       # Component schemas (Identity, Hebbian, FlyGNN, etc.)
│   ├── systems.py                                          # Stateless system logic processors
│   └── test_ecs.py                                         # Unit test verification suite
├── modelfiles/                                             # Free offline Ollama model definitions
│   ├── Modelfile.hermes3                                   # Studio/Agency build & orchestration agent
│   └── Modelfile.tinyllama                                 # Sovereign persona edge agent
└── personas/                                               # Canon persona definitions & traits
    └── canon_personas.json                                 # 9 Canon personas (Ezra, Maren, Dev, Nyx, etc.)
```

---

## Quickstart & Local Verification

### 1. Run ECS Unit Tests (No Network Required)
```bash
python -m unittest ecs.test_ecs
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
