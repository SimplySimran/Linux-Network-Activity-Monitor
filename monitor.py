import psutil
import time


class NetworkMonitor:

    def __init__(self):
        self.previous_stats = psutil.net_io_counters()
        self.start_time = time.time()

    def get_network_stats(self):

        current_stats = psutil.net_io_counters()

        # Calculate data transferred since last reading
        uploaded = current_stats.bytes_sent - self.previous_stats.bytes_sent
        downloaded = current_stats.bytes_recv - self.previous_stats.bytes_recv

        # Calculate speed in KB/s
        upload_speed = uploaded / 1024
        download_speed = downloaded / 1024

        # Update previous statistics
        self.previous_stats = current_stats

        return {
            "upload_speed": round(upload_speed, 2),
            "download_speed": round(download_speed, 2),
            "total_uploaded": current_stats.bytes_sent,
            "total_downloaded": current_stats.bytes_recv
        }

    def get_interfaces(self):
        interfaces = psutil.net_if_stats()

        result = {}

        for name, stats in interfaces.items():
            result[name] = {
                "is_up": stats.isup,
                "speed": stats.speed,
                "mtu": stats.mtu
            }

        return result

    def get_uptime(self):
        return round(time.time() - self.start_time, 2)