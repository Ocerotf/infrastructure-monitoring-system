import psutil, socket, time

def collect():
    return {
        "timestamp": int(time.time()),
        "hostname": socket.gethostname(),
        "cpu": psutil.cpu_percent(interval=0.2),
        "memory": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage("/").percent,
        "network_sent": psutil.net_io_counters().bytes_sent,
        "network_received": psutil.net_io_counters().bytes_recv
    }
