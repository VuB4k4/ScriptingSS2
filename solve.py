print("[*] Starting Log Analysis Tool...")

# Define input and output files
input_file = "server.log"
output_file = "hacker_ips.txt"

try:
    with open(input_file, "r") as f_in:
        with open(output_file, "w") as f_out:
            
            count = 0 # Counter for found hackers
            
            for line in f_in:
                # 1. Clean the log line (remove whitespace/newlines)
                line = line.strip()
                
                # 2. Logic: Find intruders accessing the admin panel
                if "/admin" in line:
                    # Log structure: IP - - [Date] "Request"...
                    # We split the string by " - - " to isolate the IP
                    parts = line.split(" - - ")
                    
                    # The first element (index 0) is the IP address
                    ip = parts[0]
                    
                    print(f"[!] WARNING: Detected IP {ip} accessing Admin!")
                    
                    # 3. Save the IP to the report file
                    f_out.write(ip + "\n")
                    count += 1

    print(f"[*] Done. Found {count} suspicious IPs. Check file: {output_file}")

except FileNotFoundError:
    print(f"[X] Error: File '{input_file}' not found. Did you run wget?")
except Exception as e:
    print(f"[X] Unexpected error: {e}")
