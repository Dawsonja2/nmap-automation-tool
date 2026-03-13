#parser function that passes in the scanner argument from scanner.py

def parse_results(scanner):

    #create an empty array called results
    results = []

    #nested for loop that loops through all hosts, protocols, and ports
    for host in scanner.all_hosts():
        for protocol in scanner[host].all_protocols():
            ports = scanner[host][protocol].keys()

            #for all ports, make a service that includes host,protocol, and port
            for port in ports:
                service = scanner[host][protocol][port]['name']

                #append all to results to avoid overwriting
                results.append({
                    "host": host,
                    "port": port,
                    "service": service
                })
    # return results
    return results