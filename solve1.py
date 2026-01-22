print("[*] Cleaning junk data...")

input_file = "raw_dump.txt"
output_file = "combo_list.txt"

try:
    with open(input_file, "r") as f_in:
        with open(output_file, "w") as f_out:
            
            for line in f_in:
                line = line.strip()
                
                # Skip empty lines (if any)
                if not line:
                    continue

                # Original Line: "ID:001 | User:admin | Pass:supersecret123 | Role:Root"
                
                # STEP 1: Split the line by the pipe symbol " | "
                parts = line.split(" | ")
                # Now parts = ['ID:001', 'User:admin', 'Pass:supersecret123', 'Role:Root']
                
                # STEP 2: Extract the User and Pass parts
                # User is at index 1 ('User:admin')
                user_part = parts[1] 
                # Pass is at index 2 ('Pass:supersecret123')
                pass_part = parts[2]
                
                # STEP 3: Remove the labels "User:" and "Pass:" to get real values
                # We split by ":" and take the second part (index 1)
                real_user = user_part.split(":")[1] 
                real_pass = pass_part.split(":")[1] 
                
                # STEP 4: Combine them into "user:pass" format using f-string
                combo = f"{real_user}:{real_pass}\n"
                
                # Write to file and print to screen for verification
                f_out.write(combo)
                print(f"[+] Cleaned: {combo.strip()}")
                
    print(f"[*] Success! Wordlist saved to: {output_file}")

except FileNotFoundError:
    print(f"[X] Error: File '{input_file}' not found. Please wget it first!")
except IndexError:
    print("[X] Data Format Error: A line in the file has an incorrect format.")
