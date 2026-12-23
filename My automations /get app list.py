import os


def get_mac_apps():
    app_directories = ["/Applications", os.path.expanduser("~/Applications")]

    apps = set()

    for directory in app_directories:
        if os.path.exists(directory):
            try:
                # Look for files/folders ending in .app
                items = os.listdir(directory)
                for item in items:
                    if item.endswith(".app"):
                        # Remove the '.app' extension for a cleaner name
                        app_name = item[:-4]
                        apps.add(app_name)
            except Exception as e:
                print(f"Error reading {directory}: {e}")

    sorted_apps = sorted(list(apps))
    print(f"Found {len(sorted_apps)} installed applications:\n")
    for app in sorted_apps:
        print(app)


if __name__ == "__main__":
    get_mac_apps()