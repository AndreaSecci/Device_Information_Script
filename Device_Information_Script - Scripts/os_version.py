import winreg
import platform


class OS_Version():
    def get_windows_version_accurately():
        if platform.system() != "Windows":
            return f"{platform.system()} {platform.release()} ({platform.version()})"
        try:
            key = winreg.OpenKey(
                winreg.HKEY_LOCAL_MACHINE,
                r"SOFTWARE\Microsoft\Windows NT\CurrentVersion"
            )

            build_number, _ = winreg.QueryValueEx(key, "CurrentBuild")
            display_version, _ = winreg.QueryValueEx(key, "DisplayVersion")
            edition, _ = winreg.QueryValueEx(key, "EditionID")
            release_id = None

            try:
                release_id, _ = winreg.QueryValueEx(key, "ReleaseId")
            except FileNotFoundError:
                pass  # Newer versions might not use ReleaseId

            product_name, _ = winreg.QueryValueEx(key, "ProductName")
            major_build = int(build_number)

            edition_map = {
                "Core": "Home",
                "Professional": "Pro",
                "Education": "Education",
                "Enterprise": "Enterprise"
            }
            pretty_edition = edition_map.get(edition, edition)  # fallback to raw name if unknown

            if "Server" in product_name:
                os_version = product_name
            elif major_build >= 22000:
                os_version = "Windows 11"
            else:
                os_version = "Windows 10"

            version_details = f"{os_version} {pretty_edition}"
            if display_version:
                version_details += f", Version {display_version}"
            elif release_id:
                version_details += f", Release {release_id}"

            return version_details

        except Exception as e:
            return f"Unable to determine Windows version: {e}"

    # Example usage
    # print(get_windows_version_accurately())