"""
DE-FRAYMED: Sovereign Entity-Component System (ECS) Architecture
Project Nomad Offline Agentic Runtime
"""

from .core import Entity, Component, System, EntityManager, SynapsePacket, SynapseBus
from .components import (
    IdentityComponent,
    PsychologicalComponent,
    TraitVectorComponent,
    HebbianMemoryComponent,
    FlyGNNBrainComponent,
    ModelBindingComponent,
    ToolGrantComponent,
    ReceiptLedgerComponent,
    StudioMediaComponent,
    PhysicsBodyComponent,
)
from .systems import (
    IntentRouterSystem,
    HebbianLearningSystem,
    BabelTranslationSystem,
    FlyGNNNeuromorphicSystem,
    CouncilDeliberationSystem,
    ProvenanceReceiptSystem,
)

__all__ = [
    "Entity",
    "Component",
    "System",
    "EntityManager",
    "SynapsePacket",
    "SynapseBus",
    "IdentityComponent",
    "PsychologicalComponent",
    "TraitVectorComponent",
    "HebbianMemoryComponent",
    "FlyGNNBrainComponent",
    "ModelBindingComponent",
    "ToolGrantComponent",
    "ReceiptLedgerComponent",
    "StudioMediaComponent",
    "PhysicsBodyComponent",
    "IntentRouterSystem",
    "HebbianLearningSystem",
    "BabelTranslationSystem",
    "FlyGNNNeuromorphicSystem",
    "CouncilDeliberationSystem",
    "ProvenanceReceiptSystem",
]
