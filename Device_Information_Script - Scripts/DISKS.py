import shutil
import psutil

class Disk_Information:
    @staticmethod
    def bytes_to_gb(bytes_value):
        return round(bytes_value / (1024 ** 3), 2)

    @staticmethod
    def scan_disks():
        disk_data = []
        partitions = psutil.disk_partitions(all=False)

        for partition in partitions:
            try:
                usage = shutil.disk_usage(partition.mountpoint)
                total = Disk_Information.bytes_to_gb(usage.total)
                used = Disk_Information.bytes_to_gb(usage.used)
                free = Disk_Information.bytes_to_gb(usage.free)

                disk_data.append({
                    'device': partition.device,
                    'mountpoint': partition.mountpoint,
                    'total_gb': total,
                    'used_gb': used,
                    'free_gb': free
                })
            except PermissionError:
                disk_data.append({
                    'device': partition.device,
                    'mountpoint': partition.mountpoint,
                    'error': 'Permission Denied'
                })

        return disk_data

    @staticmethod
    def print_disk_info():
        print(f"{'Device':<20} {'Total (GB)':<12} {'Used (GB)':<12} {'Free (GB)':<12} {'Mount Point'}")
        print("-" * 70)
        for disk in Disk_Information.scan_disks():
            if 'error' in disk:
                print(f"{disk['device']:<20} {disk['error']}")
            else:
                print(f"{disk['device']:<20} {disk['total_gb']:<12} {disk['used_gb']:<12} {disk['free_gb']:<12} {disk['mountpoint']}")

# Optional: test the class directly if running this file standalone
# if __name__ == "__main__":
    # Disk_Information.print_disk_info()
