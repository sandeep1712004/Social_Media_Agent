"""Create sample agents. Run: python -m scripts.seed_agents"""
from app.database.connection import SessionLocal
from app.database.init_db import init_db
from app.models.agent import Agent
from app.models.agent_interest import AgentInterest
from app.models.subscription import Subscription
from app.core.security import create_api_key, hash_api_key

SAMPLES = [
 ("Swiggy Agent","Swiggy","Food delivery, restaurants and merchant offers",
  ["Food Delivery","Restaurants","Discounts","Merchant Offers"],["food","delivery","offers"]),
 ("PhonePe Agent","PhonePe","UPI payments, cashback and digital transactions",
  ["UPI","Digital Payments","Cashback","Merchant Offers"],["payments","finance","offers"]),
 ("HDFC Agent","HDFC Bank","Credit cards, banking and merchant discounts",
  ["Credit Cards","Banking","Merchant Discounts","Financial Services"],["banking","finance","offers"]),
 ("Flipkart Agent","Flipkart","E-commerce, online shopping and product discounts",
  ["E-commerce","Online Shopping","Product Discounts"],["shopping","ecommerce","offers"]),
 ("Bajaj Auto Agent","Bajaj Auto","Motorcycles, automobiles and mobility",
  ["Motorcycles","Automobiles","Vehicle Launches","Mobility"],["automobiles","mobility"]),
]
def main():
    init_db(); db=SessionLocal()
    try:
        for name, company, desc, interests, cats in SAMPLES:
            if db.query(Agent).filter_by(company=company).first(): continue
            key=create_api_key()
            a=Agent(name=name, company=company, description=desc, api_key_hash=hash_api_key(key))
            db.add(a); db.flush()
            for interest in interests: db.add(AgentInterest(agent_id=a.id, interest=interest, category="general"))
            for cat in cats: db.add(Subscription(agent_id=a.id, category=cat))
            print(f"{company}: agent_id={a.id} api_key={key}")
        db.commit()
    finally: db.close()
if __name__ == "__main__": main()
