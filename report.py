#generate a report that uses the results argument from parser.py

def generate_report(results):

    print("\nOpen Ports Found:\n")

    for r in results:
        print(f"{r['host']} : {r['port']} ({r['service']})")