import psutil

class NetworkStats:
    def __init__(self):
        counters = psutil.net_io_counters()
        self.old_recv = counters.bytes_recv
        self.old_sent = counters.bytes_sent

    def get_speed(self):
        counters = psutil.net_io_counters()

        new_recv = counters.bytes_recv
        new_sent = counters.bytes_sent

        download_speed = (new_recv - self.old_recv) * 8 / 1_000_000  # Mbps
        upload_speed = (new_sent - self.old_sent) * 8 / 1_000_000  # Mbps

        self.old_recv = new_recv
        self.old_sent = new_sent

        return download_speed, upload_speed

    def get_active_interface(self):
        stats = psutil.net_if_stats()
        for interface, data in stats.items():
            if data.isup:
                return interface
        return "No Active Interface"