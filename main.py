from database.connection import engine
from database.models import Base
from core.sniffer import start_sniffer

Base.metadata.create_all(bind=engine)

print("Database Initialized")

start_sniffer()