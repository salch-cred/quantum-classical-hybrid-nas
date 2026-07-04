from src.nas_agent import QuantumNASAgent

agent = QuantumNASAgent()
best_config = agent.search_best_configuration()
print("Discovered optimal Quantum-Classical layout topology:", best_config)
