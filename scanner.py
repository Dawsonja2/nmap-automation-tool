import nmap
import sys
from parser import parse_results
from report import generate_report

#run scan function
#passes in a target IP address as the argument
#prints out message alerting user that scan is underway
#scanner object performs scan with two flags
#-sV detects services and -T4 performs a faster scan
#result of scan is returned
def run_scan(target):
    scanner = nmap.PortScanner()

    print(f"Scanning {target}...")

    scanner.scan(target, arguments='-sV -T4')

    return scanner

def main():

    if len(sys.argv) < 2:
      print("Usage: python scanner.py 127.0.0.1")
      sys.exit(1)

    target = sys.argv[1]
    scan = run_scan(target)

    results = parse_results(scan)

    generate_report(results)

if __name__ == "__main__":
  main()