import subprocess
import platform


class Windows_Updates:
    @staticmethod
    def check_windows_updates():
        if platform.system() != "Windows":
            return "Not applicable, only available for Windows OS"

        try:
            # Use PowerShell to check pending updates without PSWindowsUpdate
            command = [
                "powershell",
                "-Command",
                "(New-Object -ComObject Microsoft.Update.Session).CreateUpdateSearcher().Search('IsInstalled=0').Updates.Count"
            ]
            output = subprocess.check_output(command, stderr=subprocess.DEVNULL)
            result = output.decode().strip()

            if result.isdigit() and int(result) > 0:
                return f"Updates available: {result} update(s) pending. Go to Settings > Windows Updates > click on Check for Updates. Additionally, go to Advanced options > View optional updates, then check them all and run them. Your computer might need to be restarted."
            else:
                return "Your device is up to date!"

        except subprocess.CalledProcessError:
            return "Unable to check for updates (permission issue)"
        except Exception as e:
            return f"Error: {e}"


if __name__ == "__main__":
    print(Windows_Updates.check_windows_updates())



