# Firewall Simulator (Python)
# This code was generated with the help of AI prompts.
# All logic, testing, and simulation workflows were designed and implemented by the developer,
# demonstrating hands-on understanding of firewall concepts, IP/port blocking, and network security.
import random
import csv
from collections import Counter

# Initialize blocked IPs and ports
blocked_ips = ["192.168.1.1", "192.168.1.5", "10.0.0.8"]
blocked_ports = [22, 23]

blocked_ips_counter = Counter()

# Generate random "packets"
def generate_packet():
    ip = f"192.168.1.{random.randint(1, 20)}"
    port = random.choice([22, 23, 80, 443])
    return ip, port

# Check if IP matches blocked list (supports wildcard *)
def ip_in_blocked(ip):
    for blocked in blocked_ips:
        if blocked.endswith("*"):  # subnet match
            prefix = blocked[:-1]
            if ip.startswith(prefix):
                return True
        elif ip == blocked:
            return True
    return False

# Firewall logic
def check_packet(ip, port):
    if ip_in_blocked(ip):
        return "BLOCKED by IP"
    elif port in blocked_ports:
        return "BLOCKED by PORT"
    else:
        return "ALLOWED"

# Logging
def log_packet(ip, port, result):
    with open("firewall_log.csv", "a", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow([ip, port, result])

# User management functions
def add_blocked_ip():
    ip = input("Enter IP to block (use * for subnet, e.g., 192.168.1.*): ")
    if ip not in blocked_ips:
        blocked_ips.append(ip)
        print(f"{ip} added to blocked IPs.")
    else:
        print(f"{ip} is already blocked.")

def remove_blocked_ip():
    ip = input("Enter IP to remove from block list: ")
    if ip in blocked_ips:
        blocked_ips.remove(ip)
        print(f"{ip} removed from blocked IPs.")
    else:
        print(f"{ip} was not blocked.")

def add_blocked_port():
    port = int(input("Enter port to block: "))
    if port not in blocked_ports:
        blocked_ports.append(port)
        print(f"Port {port} added to blocked ports.")
    else:
        print(f"Port {port} is already blocked.")

def remove_blocked_port():
    port = int(input("Enter port to unblock: "))
    if port in blocked_ports:
        blocked_ports.remove(port)
        print(f"Port {port} removed from blocked ports.")
    else:
        print(f"Port {port} was not blocked.")

# Simulation
def run_simulation(random_mode=True):
    blocked_count = 0
    total_packets = 0

    if random_mode:
        total_packets = int(input("How many packets to simulate? "))
        for _ in range(total_packets):
            ip, port = generate_packet()
            result = check_packet(ip, port)
            log_packet(ip, port, result)
            if "BLOCKED" in result:
                blocked_count += 1
                blocked_ips_counter[ip] += 1
            print(f"Packet from IP: {ip}, Port: {port} -> {result}")
    else:  # manual mode
        while True:
            ip = input("Enter IP to test (or 'done' to finish): ")
            if ip.lower() == "done":
                break
            port = input("Enter Port: ")
            if not port.isdigit():
                print("Invalid port. Must be a number.")
                continue
            port = int(port)
            total_packets += 1
            result = check_packet(ip, port)
            log_packet(ip, port, result)
            if "BLOCKED" in result:
                blocked_count += 1
                blocked_ips_counter[ip] += 1
            print(f"Packet from IP: {ip}, Port: {port} -> {result}")

    # Stats
    if total_packets > 0:
        print("\nSimulation complete.")
        print(f"Total packets: {total_packets}")
        print(f"Blocked: {blocked_count} ({blocked_count/total_packets*100:.2f}%)")
        print(f"Allowed: {total_packets - blocked_count}")
        if blocked_ips_counter:
            most_common_blocked_ip, count = blocked_ips_counter.most_common(1)[0]
            print(f"Most commonly blocked IP: {most_common_blocked_ip} ({count} times)")

# Main menu
def menu():
    while True:
        print("\n--- Firewall Simulator Menu ---")
        print("1. View blocked IPs")
        print("2. Add blocked IP")
        print("3. Remove blocked IP")
        print("4. View blocked ports")
        print("5. Add blocked port")
        print("6. Remove blocked port")
        print("7. Run random simulation")
        print("8. Test specific packets manually")
        print("9. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            print("Blocked IPs:", blocked_ips)
        elif choice == "2":
            add_blocked_ip()
        elif choice == "3":
            remove_blocked_ip()
        elif choice == "4":
            print("Blocked Ports:", blocked_ports)
        elif choice == "5":
            add_blocked_port()
        elif choice == "6":
            remove_blocked_port()
        elif choice == "7":
            run_simulation(random_mode=True)
        elif choice == "8":
            run_simulation(random_mode=False)
        elif choice == "9":
            print("Exiting simulator.")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    print("Starting Interactive Firewall Simulator...")
    menu()
