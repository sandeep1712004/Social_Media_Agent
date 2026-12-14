from app.models.agent import Agent
def get_agent(db, agent_id): return db.get(Agent, agent_id)
def list_agents(db): return db.query(Agent).all()
