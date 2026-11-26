from monitor import NetworkMonitor
import time

monitor = NetworkMonitor()

print("Network Monitor Started")
print("--------------------")

while True:

    stats = monitor.get_network_stats()

    print("\nNetwork Statistics")
    print("Upload Speed:", stats["upload_speed"], "KB/s")
    print("Download Speed:", stats["download_speed"], "KB/s")

    print("Total Uploaded:",
          round(stats["total_uploaded"] / (1024 * 1024), 2), "MB")

    print("Total Downloaded:",
          round(stats["total_downloaded"] / (1024 * 1024), 2), "MB")

    print("\nInterfaces:")

    interfaces = monitor.get_interfaces()

    for name, info in interfaces.items():
        print(name, "->", "UP" if info["is_up"] else "DOWN")

    time.sleep(1)