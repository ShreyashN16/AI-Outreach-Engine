import sys
from app.outreach_engine import run_outreach

if len(sys.argv) < 3:
    print("Usage: python run.py <excel_file> <sector>")
    exit()

file_path = sys.argv[1]
sector = sys.argv[2]

run_outreach(file_path, sector)