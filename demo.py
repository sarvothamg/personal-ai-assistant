import argparse, json
from pathlib import Path
from lab import *

def run(data):
    return daily_plan(data['tasks'],data['today'],data['budget_minutes'])

def main():
    parser=argparse.ArgumentParser(description="Personal Planning Assistant")
    parser.add_argument("fixture",type=Path)
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    result=run(json.loads(args.fixture.read_text(encoding="utf-8")))
    output=result if isinstance(result,str) else json.dumps(result,indent=2)+"\n"
    if args.output: args.output.write_text(output,encoding="utf-8")
    else: print(output)

if __name__=="__main__": main()
