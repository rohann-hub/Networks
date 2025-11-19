import psutil
import platform
import subprocess

def ping_test(host="8.8.8.8"):


    param = "-n" if platform.system().lower() == "windos" else "-c"
    command = ["ping",param, '2', host]

    try:
        output = subprocess.run(command , stdout=subprocess.PIPE, stderr=subprocess.PIPE )
        return output.returncode == 0
    except Exception:
        return False
    
def check_network_interfaces():
    interfaces = psutil.net_if_addrs()
    stats = psutil.net_if_stats()

    print("Network Interfaces Status:")

    for interface, addrs in interfaces.items():
        print(f"\nInterface: {interface}")

        if interface in stats and stats[interface].isup:
            print("Status  : ✅ UP")
        else:
            print("Status  : ❌ DOWN")
            continue
        
        
        ipv4_found = False
        for addr in addrs:
            if addr.family.name == 'AF_INET':
                ipv4_found = True
                print(f"IPv4    : ✅ {addr.address}")
        
        if not ipv4_found:
            print("IPv4    : ❌ No IPv4 Assigned")
            continue
        
        
        if ping_test():
            print("Network : ✅ Internet Connected")
        else:
            print("Network : ❌ No Internet Access")

if __name__ == "__main__":
    check_network_interfaces()