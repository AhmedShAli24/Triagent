import os
from dotenv import load_dotenv

load_dotenv()

ABUSEIPDB_API_KEY = os.getenv("ABUSEIPDB_API_KEY")
VIRUSTOTAL_API_KEY = os.getenv("VIRUSTOTAL_API_KEY")

if not ABUSEIPDB_API_KEY:
     raise RuntimeError("ABUSEIPDB_API_KEY is missing. Add it to your .env file")
     
if not VIRUSTOTAL_API_KEY:
     raise RuntimeError("VIRUSTOTAL_API_KEY is missing. Add it to your .env file ")