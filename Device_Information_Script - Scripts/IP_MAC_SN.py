import platform
import socket
import uuid
import subprocess

class Useful_Codes:
    @staticmethod
    def get_serial_number():
        try:
            if platform.system() == "Windows":
                output = subprocess.check_output("wmic bios get serialnumber", shell=True)
                return output.decode().split('\n')[1].strip()
            else:
                return "Unsupported operating system, this is for Windows only"
        except Exception as e:
            return f"Error: {e}"

    @staticmethod
    def get_ip_address():
        try:
            hostname = socket.gethostname()
            return socket.gethostbyname(hostname)
        except Exception as e:
            return f"Error: {e}"

    @staticmethod
    def get_mac_address():
        try:
            mac = uuid.getnode()
            return ':'.join(f'{(mac >> ele) & 0xff:02X}' for ele in range(40, -1, -8))
        except Exception as e:
            return f"Error: {e}"

    @staticmethod
    def main():
        print("Serial Number:", Useful_Codes.get_serial_number())
        print("IP Address:", Useful_Codes.get_ip_address())
        print("MAC Address:", Useful_Codes.get_mac_address())

# Run the main method
if __name__ == "__main__":
    Useful_Codes.main()
