import nmap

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