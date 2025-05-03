import datetime
import speedtest

def internet_speed_test():
    try:
        curr_time = datetime.datetime.now().strftime('%H:%M')
        print(f"[{curr_time}] Running speed test...")

        s = speedtest.Speedtest()
        s.get_best_server()
        download_speed = s.download()
        upload_speed = s.upload()

        download_mbps = round(download_speed / 1_000_000, 2)
        upload_mbps = round(upload_speed / 1_000_000, 2)

        print(f"[{curr_time}] Test completed:")
        print(f"  Download: {download_mbps} Mbps")
        print(f"  Upload:   {upload_mbps} Mbps")

    except Exception as e:
        print(f"[{curr_time}] Error during speed test: {e}")

if __name__ == "__main__":
    internet_speed_test()
