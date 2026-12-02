import shutil


def disk_usage(path):
    total, used, free = shutil.disk_usage(path)

    total_gb = total / (1024 ** 3)
    used_gb = used / (1024 ** 3)
    free_gb = free / (1024 ** 3)

    return total_gb, used_gb, free_gb


# Testing
result = disk_usage("D:\\")

print("Total Storage:", round(result[0], 2), "GB")
print("Used Storage:", round(result[1], 2), "GB")
print("Free Storage:", round(result[2], 2), "GB")