import subprocess
print("="*60)
print("PORT SCANNER - Detecting Open Ports")
print("="*60)
result = subprocess.run("netstat -ano", shell=True, capture_output=True, text=True)
listening_count = 0
output_lines = []
print("\nLISTENING PORTS:")
print("-"*60)
for line in result.stdout.split('\n'):
    if 'LISTENING' in line:
        print(line)
        output_lines.append(line)
        listening_count += 1
print("-"*60)
print(f"Total listening ports: {listening_count}")
print("="*60)
with open("scan_results.txt", "w") as file:
    file.write("PORT SCANNER RESULTS\n")
    file.write("="*60 + "\n")
    for line in output_lines:
        file.write(line + "\n")
    file.write("-"*60 + "\n")
    file.write(f"Total listening ports: {listening_count}\n")
print("\nResults saved to scan_results.txt")

