import platform
import subprocess

def check_internet(host):
   
    param = "-n" if platform.system().lower() == "windows" else "-c"
    command = ["ping", param, "2", host]  

    try:
        output = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        
        if output.returncode == 0:
            print(f" Internet is Working — Ping to {host} Successful")
        else:
            print(f" Ping Failed — No Internet Access or Host Unreachable: {host}")
    
    except Exception as e:
        print("⚠ Error Occurred:", e)

if __name__ == "__main__":
    host = input("Enter a website or IP to ping : ")
    check_internet(host)
